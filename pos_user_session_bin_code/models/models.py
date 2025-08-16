# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class pos_user_session_pos_usr_bin_code(models.Model):
#     _name = 'pos_user_session_bin_code.pos_user_session_bin_code'
#     _description = 'pos_user_session_bin_code.pos_user_session_bin_code'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

