from odoo import models, fields

class Provider(models.Model):
    _name = 'pos.provider'
    _inherits = {'res.partner': 'partner_id'}

    partner_id = fields.Many2one(
        'res.partner',
        string="Partner",
        required=True,
    )