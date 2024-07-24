/** @odoo-module */

import { patch } from "@web/core/utils/patch";
import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";
import { Component } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { ErrorPopup } from "@point_of_sale/app/errors/popups/error_popup";
import { ConfirmPopup } from "@point_of_sale/app/utils/confirm_popup/confirm_popup";
import { useService } from "@web/core/utils/hooks";


patch(ProductScreen.prototype, {

    /**
     * @override
     */
    async updateSelectedOrderline({ buffer, key }) {
        super.updateSelectedOrderline({ buffer, key });
        var selectedLine = this.currentOrder.get_selected_orderline();
        if(!this.currentOrder.is_empty() && this.currentOrder.get_order_total_discount_line() || (selectedLine && selectedLine.get_promotion())){
            let promotion = selectedLine.get_promotion();
            if(promotion.promotion_type == 'discount_total'){
                return false;
            }
        }
    },
//    async _setValue(val){
//        var selectedLine = this.currentOrder.get_selected_orderline();
//        var _lines = this.currentOrder.get_orderlines();
//        if(this.currentOrder.is_empty() || selectedLine.get_unique_child_id()){
//            return;
//        }
//
//        if(val === 'remove' || !val){
//            if(selectedLine && selectedLine.get_promotion()){
//                var promotion = selectedLine.get_promotion();
//                const { confirmed } = await this.popup.add(ConfirmPopup, {
//                        title: _t('Contain'+ promotion.promotion_code + 'Promotion'),
//                        body: 'Are you sure you want to remove this line?',
//                    });
//                if (!confirmed)
//                    return;
//                if (promotion.promotion_type in ['quantity_discount', 'quantity_price', 'discount_on_multi_category']) {
//                    selectedLine.set_quantity(val);
//                    selectedLine.set_unit_price(val);
//                    selectedLine.set_discount(0);
//                    selectedLine.set_promotion(false);
//                }else if(promotion.promotion_type == 'discount_on_multi_product'){
//                    const combinationId = selectedLine.get_combination_id();
//                    selectedLine.set_quantity(val);
//                    selectedLine.set_unit_price(val);
//                    _lines.forEach(function(line){
//                        if(line.get_combination_id() === combinationId){
//                            line.set_discount(0);
//                            line.set_combination_id();
//                            line.set_promotion(false);
//                        }
//                    })
//                    super._setValue(val);
//                }else if(promotion.promotion_type === 'buy_x_get_dis_y'){
//                    selectedLine.set_promotion(null);
//                    selectedLine.set_promotion_disc_child_id(null)
//                    selectedLine.set_discount(0)
//                    super._setValue(val);
////                            this.currentOrder.apply_pos_promotion();
//                    this.currentOrder.apply_pos_order_discount_total();
//                }
//            }else if(selectedLine && selectedLine.get_unique_parent_id()){
//                super._setValue(val);
//                var childLine = this.currentOrder.get_orderline_by_unique_id(selectedLine.get_unique_parent_id());
//                this.currentOrder._unlinkOrderline(childLine);
//                selectedLine.set_unique_parent_id(false)
////                        this.currentOrder.apply_pos_promotion();
//                this.currentOrder.apply_pos_order_discount_total();
//            }else if(selectedLine && selectedLine.get_promotion_disc_parent_id()){
//                for(var _line of _lines){
//                    if(selectedLine.get_promotion_disc_parent_id() == _line.get_promotion_disc_child_id()){
//                        _line.set_promotion(false);
//                        _line.set_promotion_disc_child_id(null);
//                        _line.set_discount(0)
//                    }
//                }
//                selectedLine.set_promotion_disc_parent_id(null)
//                super._setValue(val);
////                        this.currentOrder.apply_pos_promotion();
//                this.currentOrder.apply_pos_order_discount_total();
//            }else{
//                super._setValue(val);
////                        this.currentOrder.apply_pos_promotion();
//                this.currentOrder.apply_pos_order_discount_total();
//            }
//        }else{
//            if(selectedLine && await selectedLine.get_promotion()){
//                return false;
//            } else {
//                super._setValue(val);
//                this.currentOrder.apply_pos_promotion();
//                this.currentOrder.apply_pos_order_discount_total();
//            }
//        }
//        if(this.currentOrder && this.currentOrder.get_order_total_discount()){
//            let promotion = this.currentOrder.get_order_total_discount();
//            if(promotion.total_amount > this.currentOrder.get_total_with_tax()){
//                let removeLine = this.currentOrder.get_order_total_discount_line()
//                this.currentOrder._unlinkOrderline(removeLine)
//            }
//        }
//    }
});
