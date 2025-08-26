from odoo import fields, models, api,_
from lxml import etree
import ast



class PosConfig(models.Model):
    _inherit = 'pos.config'

    bin_code = fields.Char(string='Session Bin Code', help='Code required to open this session')

    def open_ui(self):
        if not self._context.get('req_pos_bin_code',False):
            return super(PosConfig,self).open_ui()
        return {
            'name': _('Enter Bin Code'),
            'type': 'ir.actions.act_window',
            'res_model': 'pos.session.bin.code.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_pos_config_id': self.id}

        }

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        # self._get_view(view_id, view_type, **options)
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        elements = doc.xpath(f"//button[@name='open_ui']")
        for element in elements:
            el_ctx = element.get('context')
            new_ctx = "{'req_pos_bin_code':True,"
            if el_ctx and isinstance(el_ctx, str):
                el_ctx = el_ctx.replace(el_ctx.strip()[0], '').strip()
                new_ctx += el_ctx
            else:
                new_ctx += '}'
            element.set('context', new_ctx)
        res['arch'] = etree.tostring(doc)
        return res




class PosSession(models.Model):
    _inherit = 'pos.session'



    def open_frontend_cb(self):
        if not self._context.get('req_pos_bin_code',False):
            return super(PosSession,self).open_frontend_cb()
        return {
            'name': _('Enter Bin Code'),
            'type': 'ir.actions.act_window',
            'res_model': 'pos.session.bin.code.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_pos_config_id': self.config_id.id}

        }

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        # self._get_view(view_id, view_type, **options)
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        doc = etree.XML(res['arch'])
        elements = doc.xpath(f"//button[@name='open_frontend_cb']")
        for element in elements:
            el_ctx = element.get('context')
            new_ctx = "{'req_pos_bin_code':True,"
            if el_ctx and isinstance(el_ctx, str):
                el_ctx = el_ctx.replace(el_ctx.strip()[0], '').strip()
                new_ctx += el_ctx
            else:
                new_ctx += '}'
            element.set('context', new_ctx)
        res['arch'] = etree.tostring(doc)
        return res





