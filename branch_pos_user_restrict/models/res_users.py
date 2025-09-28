from odoo import fields, models


class ResUsers(models.Model):
    _inherit = 'res.users'

    pos_config_ids = fields.Many2many(
        comodel_name='pos.config',
        string='Allowed POS',
        help="Allowed Points of Sales for the user. POS managers can use all POS.",
    )

    def write(self, values):
        res = super(ResUsers, self).write(values)
        if self.ids and 'pos_config_ids' in values:
            # Invalidate the caches to apply changes on webpages
            self.env.registry.clear_cache()
            self.env['ir.rule'].clear_caches()
        return res
