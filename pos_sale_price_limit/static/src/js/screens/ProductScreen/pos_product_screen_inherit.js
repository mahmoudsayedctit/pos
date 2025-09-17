/** @odoo-module **/

import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { patch } from "@web/core/utils/patch";
import { _t } from "@web/core/l10n/translation";
import { useService } from "@web/core/utils/hooks";

patch(ProductScreen.prototype, {
    setup() {
        super.setup();
        this.dialog = useService("dialog");
        console.log("POS ProductScreen Patch Loaded");
    },

    async _setValue(val) {
        const { numpadMode } = this.pos;
        const selectedLine = this.currentOrder.get_selected_orderline();

        if (!selectedLine) {
            return super._setValue(val);
        }

        const product = selectedLine.product;
        const minLimitPrice = product.pos_min_price_limit;

        console.log("➡️ Value Entered:", val);
        console.log("➡️ Product:", product.display_name);
        console.log("➡️ Min Price Limit:", minLimitPrice);

        if (numpadMode === "price") {
            if (val < minLimitPrice) {
                this.dialog.add(AlertDialog, {
                    title: _t("Price Error"),
                    body: _t(
                        `The entered price (${val}) is less than the minimum allowed price (${minLimitPrice}).`
                    ),
                });

                val = minLimitPrice;
            }
        }

        super._setValue(val);
    },
});
