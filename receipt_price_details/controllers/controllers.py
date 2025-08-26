# -*- coding: utf-8 -*-
# from odoo import http


# class ReceiptPriceDetails(http.Controller):
#     @http.route('/receipt_price_details/receipt_price_details', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/receipt_price_details/receipt_price_details/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('receipt_price_details.listing', {
#             'root': '/receipt_price_details/receipt_price_details',
#             'objects': http.request.env['receipt_price_details.receipt_price_details'].search([]),
#         })

#     @http.route('/receipt_price_details/receipt_price_details/objects/<model("receipt_price_details.receipt_price_details"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('receipt_price_details.object', {
#             'object': obj
#         })
