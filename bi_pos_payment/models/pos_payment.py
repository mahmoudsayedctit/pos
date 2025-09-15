# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.


from odoo import fields, models, api, _
import random
from datetime import date, datetime

class PaymentNote(models.Model):
	_inherit = 'account.payment'
	
	notes_pos = fields.Text('Notes')

class POSOrderLoad(models.Model):
	_inherit = 'pos.session'


	

	def _pos_ui_models_to_load(self):
		result = super()._pos_ui_models_to_load()
		result += [
			'account.move',
			'account.journal',
		]
		return result

	def _loader_params_account_move(self):
		return {
			'search_params': {
				'domain': [['move_type','=','out_invoice'], ['state','=','posted'],['payment_state','!=','paid']],
				'fields': [
					'name','partner_id','amount_total','amount_residual','currency_id','amount_residual','state','move_type',
				],
			}
		}

	def _get_pos_ui_account_move(self, params):
		return self.env['account.move'].search_read(**params['search_params'])


	def _loader_params_account_journal(self):
		return {
			'search_params': {
				'domain': [['type','in',['cash','bank']]],
				'fields': [
					'id','name','type',
				],
			}
		}


	def _get_pos_ui_account_journal(self, params):
		return self.env['account.journal'].search_read(**params['search_params'])


	def load_pos_data(self):
		loaded_data = super(POSOrderLoad, self).load_pos_data()
		poscurrency = self.env['res.currency'].search_read(
			domain=[('active', '=', True)],
			fields=['name','symbol','position','rounding','rate'],
		)
		loaded_data['poscurrency'] = poscurrency
		return loaded_data


class POSConfigPayment(models.Model):
	_inherit = 'pos.config'
	
	allow_pos_payment = fields.Boolean('Allow POS Payments')
	allow_pos_invoice = fields.Boolean('Allow POS Invoice Payment and Validation')


class ResConfigSettings(models.TransientModel):
	_inherit = 'res.config.settings'


	allow_pos_payment = fields.Boolean(related='pos_config_id.allow_pos_payment',readonly=False)
	allow_pos_invoice = fields.Boolean(related='pos_config_id.allow_pos_invoice',readonly=False)


class pos_create_customer_payment(models.Model):
	_name = 'pos.create.customer.payment'
	_description = 'Pos Create Customer Payment'

	def create_customer_payment(self, partner_id, journal, amount, note):
		account_payment_obj = self.env['account.payment']
		values = {
			'payment_type' : "inbound",
			'amount' : amount,
			'date' : datetime.now().date(),
			'journal_id' : int(journal),
			'payment_method_id': 1,
			'notes_pos':note,
			'partner_type': 'customer',
			'partner_id': partner_id,
		}
		payment_create = account_payment_obj.sudo().create(values)
		payment_create.action_post() # Confirm Account Payment
		return True
		
	def create_customer_payment_inv(self, partner_id, journal, amount, invoice, note):
		payment_object = self.env['account.payment']
		partner_object = self.env['res.partner']
		inv_obj = self.env['account.move'].search([('id','=',invoice['id'])],limit=1)
		
		vals = {
			'payment_type':'inbound', 
			'partner_type':'customer', 
			'partner_id':partner_id, 
			'journal_id':int(journal),
			'currency_id': inv_obj.currency_id.id,
			'ref': inv_obj.name,
			'notes_pos':note,
			'amount':amount, 
			'date': fields.Date.today(), 
			'payment_method_id':1,
			
		}
		
		a = payment_object.create(vals) # Create Account Payment
		a.action_post() # Confirm Account Payment

		to_reconcile = []
		to_reconcile.append(inv_obj.line_ids)
		domain = [('account_id.account_type', 'in', ('asset_receivable', 'liability_payable')), ('reconciled', '=', False)]
		for payment_object, lines in zip(a, to_reconcile):
			payment_lines = payment_object.line_ids.filtered_domain(domain)
			for account in payment_lines.account_id:
				(payment_lines + lines)\
					.filtered_domain([('account_id', '=', account.id), ('reconciled', '=', False)])\
					.reconcile()			
		return True
	

