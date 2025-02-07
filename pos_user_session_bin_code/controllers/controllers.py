# -*- coding: utf-8 -*-
# from odoo import http


# class PosUserSessionBinCode(http.Controller):
#     @http.route('/pos_user_session_bin_code/pos_user_session_bin_code', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/pos_user_session_bin_code/pos_user_session_bin_code/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('pos_user_session_bin_code.listing', {
#             'root': '/pos_user_session_bin_code/pos_user_session_bin_code',
#             'objects': http.request.env['pos_user_session_bin_code.pos_user_session_bin_code'].search([]),
#         })

#     @http.route('/pos_user_session_bin_code/pos_user_session_bin_code/objects/<model("pos_user_session_bin_code.pos_user_session_bin_code"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('pos_user_session_bin_code.object', {
#             'object': obj
#         })

