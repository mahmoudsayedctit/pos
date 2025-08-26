# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models
from datetime import datetime, date


class PosSession(models.Model):
    _inherit = 'pos.session'

    def _pos_data_process(self, loaded_data):
        super()._pos_data_process(loaded_data)
        loaded_data['promotions_by_id'] = {promo['id']: promo for promo in loaded_data['pos.promotion']}
        loaded_data['pos_conditions_by_id'] = {promo['id']: promo for promo in loaded_data['pos.conditions']}
        loaded_data['get_discount_by_id'] = {promo['id']: promo for promo in loaded_data['get.discount']}
        loaded_data['get_qty_discount_by_id'] = {value['id']: value for value in loaded_data['quantity.discount']}
        loaded_data['pos_qty_discount_amt_by_id'] = {promo['id']: promo for promo in
                                                     loaded_data['quantity.discount.amt']}
        loaded_data['pos_discount_multi_prods_by_id'] = {disc['id']: disc for disc in
                                                         loaded_data['discount.multi.products']}
        loaded_data['pos_discount_multi_category_by_id'] = {disc['id']: disc for disc in
                                                            loaded_data['discount.multi.categories']}
        loaded_data['pos_discount_above_price'] = {price['id']: price for price in loaded_data['discount.above.price']}

    def _pos_ui_models_to_load(self):
        result = super()._pos_ui_models_to_load()
        result += [
            'pos.promotion',
            'pos.conditions',
            'get.discount',
            'quantity.discount',
            'quantity.discount.amt',
            'discount.multi.products',
            'discount.multi.categories',
            'discount.above.price',
        ]
        return result

    def _get_pos_ui_pos_conditions(self, params):
        return self.env['pos.conditions'].search_read(**params['search_params'])

    def _loader_params_pos_conditions(self):
        return {'search_params': {'domain': [], 'fields': ['pos_promotion_rel','product_x_id','operator','quantity','product_y_id','quantity_y']}}

    def _get_pos_ui_get_discount(self, params):
        return self.env['get.discount'].search_read(**params['search_params'])

    def _loader_params_get_discount(self):
        return {'search_params': {'domain': [], 'fields': ['pos_quantity_dis_rel','product_id_dis','qty','discount_dis_x']}}

    def _get_pos_ui_quantity_discount(self, params):
        return self.env['quantity.discount'].search_read(**params['search_params'])

    def _loader_params_quantity_discount(self):
        return {'search_params': {'domain': [], 'fields': ['pos_quantity_rel','quantity_dis','discount_dis']}}

    def _get_pos_ui_quantity_discount_amt(self, params):
        return self.env['quantity.discount.amt'].search_read(**params['search_params'])

    def _loader_params_quantity_discount_amt(self):
        return {'search_params': {'domain': [], 'fields': ['pos_quantity_amt_rel','quantity_amt','discount_price']}}

    def _get_pos_ui_discount_multi_categories(self, params):
        return self.env['discount.multi.categories'].search_read(**params['search_params'])

    def _loader_params_discount_multi_categories(self):
        return {'search_params': {'domain': [], 'fields': ['multi_category_dis_rel','category_discount','category_ids']}}

    def _get_pos_ui_discount_multi_products(self, params):
        return self.env['discount.multi.products'].search_read(**params['search_params'])

    def _loader_params_discount_multi_products(self):
        return {'search_params': {'domain': [], 'fields': ['multi_product_dis_rel','products_discount','products_total_discount','discount_type','specific_qty','qty','qty_product_id','discount_for','product_ids','product_names']}}

    def _get_pos_ui_discount_above_price(self, params):
        return self.env['discount.above.price'].search_read(**params['search_params'])

    def _loader_params_discount_above_price(self):
        return {'search_params': {'domain': [], 'fields': ['pos_promotion_id','discount','price','discount_type','fix_price_discount','product_category_ids','product_brand_ids','free_product']}}

    def _loader_params_pos_promotion(self):
        current_date = date.today().strftime('%Y-%m-%d')
        current_day = date.today().strftime('%A')
        domain = [
            ('from_date', '<=', current_date),
            ('to_date', '>=', current_date),
            ('active', '=', True),
            ('day_of_week_ids.name', 'in', [current_day]),
        ]
        return {'search_params': {'domain': domain,
                                  'fields': ['promotion_code',
                                             'id', 'not_valid_partner_ids',
                                             'promotion_type',
                                             'from_date',
                                             'to_date',
                                             'from_time',
                                             'to_time',
                                             'day_of_week_ids',
                                             'pos_condition_ids',
                                             'pos_quantity_ids',
                                             'pos_quantity_amt_ids',
                                             'pos_quantity_dis_ids',
                                             'product_id_qty',
                                             'product_id_amt',
                                             'product_id_x_y',
                                             'multi_products_discount_ids',
                                             'multi_category_discount_ids',
                                             'total_amount',
                                             'operator',
                                             'total_discount',
                                             'discount_product',
                                             'active',
                                             'parent_product_ids',
                                             'discount_price_ids',
                                             ],
                                  'load': False}}


    def _get_pos_ui_pos_promotion(self, params):
        promotions = self.env['pos.promotion'].search_read(**params['search_params'])
        print('promotions',promotions)
        return promotions

