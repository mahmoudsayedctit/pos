from odoo import models, fields


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    pos_min_price_limit = fields.Float(
        string="POS Min Price Limit",
        help="The minimum price allowed for this product in the Point of Sale. (Powered By Ctit)"
    )


class ProductProduct(models.Model):
    _inherit = 'product.product'

    pos_min_price_limit = fields.Float(
        string="POS Min Price Limit",
        related="product_tmpl_id.pos_min_price_limit",
        help="The minimum price allowed for this product in the Point of Sale. (Powered By Ctit)"
    )


class PosSession(models.Model):
    _inherit = 'pos.session'

    def _loader_params_product_product(self):
        result = super()._loader_params_product_product()
        result['search_params']['fields'].append('pos_min_price_limit')
        print("*result", result)
        return result


