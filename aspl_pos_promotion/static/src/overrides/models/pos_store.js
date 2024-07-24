/** @odoo-module */

import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/store/pos_store";

patch(PosStore.prototype, {
    async _processData(loadedData) {
        await super._processData(...arguments);
        this.pos_promotions = loadedData["pos.promotion"];
        this.pos_conditions = loadedData["pos.conditions"];
        this.get_discount = loadedData["get.discount"];
        this.promotions_by_id = loadedData["promotions_by_id"];
        this.pos_conditions_by_id = loadedData["pos_conditions_by_id"];
        this.get_discount_by_id = loadedData["get_discount_by_id"];
        this.pos_get_qty_discount = loadedData["quantity.discount"];
        this.get_qty_discount_by_id = loadedData["get_qty_discount_by_id"];
        this.pos_qty_discount_amt = loadedData["quantity.discount.amt"];
        this.pos_qty_discount_amt_by_id = loadedData["pos_qty_discount_amt_by_id"];
        this.pos_discount_multi_prods = loadedData["discount.multi.products"];
        this.pos_discount_multi_prods_by_id = loadedData["pos_discount_multi_prods_by_id"];
        this.pos_discount_multi_category = loadedData["discount.multi.categories"];
        this.pos_discount_multi_category_by_id = loadedData["pos_discount_multi_category_by_id"];
        console.log('pos_promotions',this.pos_promotions)
    },
});
