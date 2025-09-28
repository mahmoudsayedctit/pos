# -*- coding: utf-8 -*-
from odoo import http


class PosDeliverectConnector(http.Controller):
    # @http.route("/saas/deleverict/<model('sale.order'):so>", methods=['GET', 'POST'], type='json', cors="*",auth='public', csrf=False)
    @http.route("/saas/deleverict/<string:restaurant_name>/<int:pos_id>", methods=['GET', 'POST'], type='json', cors="*",auth='public', csrf=False)
    def get_delevery_plans(self, restaurant_name=None,pos_id=None, **kwargs):
        print('soooooooooo', restaurant_name,)
        print('pos_id', pos_id,)

