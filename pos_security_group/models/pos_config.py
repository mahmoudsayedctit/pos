# -*- coding: utf-8 -*-

from odoo import models, fields, api


class PosConfig(models.Model):
    _inherit = 'pos.config'

    show_refund_button = fields.Boolean(string='Show Refund Button', compute='_get_refund_button')

    @api.depends('current_user_id')
    def _get_refund_button(self):
        for rec in self:
            if self.env.user.has_group('pos_security_group.group_show_button_refund'):
                rec.show_refund_button = True
            else:
                rec.show_refund_button = False



class PosSession(models.Model):
    _inherit = 'pos.session'


    def post_closing_cash_details(self, counted_cash):
        self = self.sudo()
        res = super(PosSession,self).post_closing_cash_details(counted_cash=counted_cash)
        return res

    def write(self, values):
        self = self.sudo()
        res = super(PosSession, self).write(values)
        return res