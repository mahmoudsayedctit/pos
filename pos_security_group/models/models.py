# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class branch_domain(models.Model):
#     _name = 'branch_domain.branch_domain'
#     _description = 'branch_domain.branch_domain'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

