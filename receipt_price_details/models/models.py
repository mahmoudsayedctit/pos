# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class receipt_price_details(models.Model):
#     _name = 'receipt_price_details.receipt_price_details'
#     _description = 'receipt_price_details.receipt_price_details'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100
