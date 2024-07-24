# -*- coding: utf-8 -*-
# from odoo import http


# class PosReceiptAdjustment(http.Controller):
#     @http.route('/ctit_pos_receipt/ctit_pos_receipt', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ctit_pos_receipt/ctit_pos_receipt/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ctit_pos_receipt.listing', {
#             'root': '/ctit_pos_receipt/ctit_pos_receipt',
#             'objects': http.request.env['ctit_pos_receipt.ctit_pos_receipt'].search([]),
#         })

#     @http.route('/ctit_pos_receipt/ctit_pos_receipt/objects/<model("ctit_pos_receipt.ctit_pos_receipt"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ctit_pos_receipt.object', {
#             'object': obj
#         })
