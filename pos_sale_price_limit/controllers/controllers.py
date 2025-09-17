# -*- coding: utf-8 -*-
# from odoo import http


# class PosSalePriceLimit(http.Controller):
#     @http.route('/pos_sale_price_limit/pos_sale_price_limit', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/pos_sale_price_limit/pos_sale_price_limit/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('pos_sale_price_limit.listing', {
#             'root': '/pos_sale_price_limit/pos_sale_price_limit',
#             'objects': http.request.env['pos_sale_price_limit.pos_sale_price_limit'].search([]),
#         })

#     @http.route('/pos_sale_price_limit/pos_sale_price_limit/objects/<model("pos_sale_price_limit.pos_sale_price_limit"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('pos_sale_price_limit.object', {
#             'object': obj
#         })

