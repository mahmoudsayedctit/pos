# -*- coding: utf-8 -*-
# from odoo import http


# class BranchDomain(http.Controller):
#     @http.route('/branch_domain/branch_domain', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/branch_domain/branch_domain/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('branch_domain.listing', {
#             'root': '/branch_domain/branch_domain',
#             'objects': http.request.env['branch_domain.branch_domain'].search([]),
#         })

#     @http.route('/branch_domain/branch_domain/objects/<model("branch_domain.branch_domain"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('branch_domain.object', {
#             'object': obj
#         })

