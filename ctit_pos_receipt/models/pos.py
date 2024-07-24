# -*- coding: utf-8 -*-

from odoo import models, fields, api


class PosConfig(models.Model):
    _inherit = 'pos.config'

    show_company_info = fields.Boolean(string='Show Company Info In Receipt', default=True)
    show_order_num = fields.Boolean(string='Show Order Number In Receipt', default=True)
    show_inv_num = fields.Boolean(string='Show Invoice Number In Receipt', default=False)

    @api.onchange('module_pos_restaurant')
    def _onchange_module_pos_restaurant(self):
        if not self.module_pos_restaurant:
            self.update({
                'show_company_info': False,
                'show_order_num': False,
                'show_inv_num': False,
            })


