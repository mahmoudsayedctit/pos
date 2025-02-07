from odoo import fields, models, api,_
from odoo.exceptions import ValidationError



class PosSessionBinCodeWizard(models.TransientModel):
    _name = 'pos.session.bin.code.wizard'
    _description = 'POS Session Bin Code Wizard'

    pos_config_id = fields.Many2one('pos.config', string='POS Config', default=lambda self: self.env.context.get('default_pos_config_id'))
    entered_bin_code = fields.Char(string='Enter Bin Code', required=True)

    def confirm_bin_code(self):
        if self.pos_config_id.bin_code and self.entered_bin_code == self.pos_config_id.bin_code:
            return self.with_context(dict(self._context,req_pos_bin_code=False)).pos_config_id.open_ui()
        else:
            raise ValidationError(_('Incorrect bin code!'))