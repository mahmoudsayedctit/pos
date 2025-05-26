/** @odoo-module */

import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/store/pos_store";
import { Order } from "@point_of_sale/app/store/models";
import { renderToElement } from "@web/core/utils/render";


patch(PosStore.prototype, {
    getReceiptHeaderData() {
        const result = super.getReceiptHeaderData(...arguments);
        const currentOrder = this.get_order();
        if (currentOrder){
                const currentPartner = currentOrder.get_partner_name();
                if (currentPartner){
                     result.currentPartner = currentPartner
                     console.log('currentPartner',currentPartner)
                }
        }
        return result;
    },
});


patch(Order.prototype, {
    async printChanges(cancelled) {
//        const result = await super.printChanges(cancelled);
        const printingChanges = this.printingChanges;
        const orderChange = this.changesToOrder(cancelled);
        const trackingNumber = this.trackingNumber;
        console.log('trackingNumber',trackingNumber)
        const paymentlines = this.paymentlines
            .filter((p) => !p.is_change)
            .map((p) => p.export_for_printing());

        const Client = this.get_partner_name();
        let isPrintSuccessful = true;
        const d = new Date();
        let hours = "" + d.getHours();
        hours = hours.length < 2 ? "0" + hours : hours;
        let minutes = "" + d.getMinutes();
        minutes = minutes.length < 2 ? "0" + minutes : minutes;
        for (const printer of this.pos.unwatched.printers) {
            const changes = this._getPrintingCategoriesChanges(
                printer.config.product_categories_ids,
                orderChange
            );
            if (changes["new"].length > 0 || changes["cancelled"].length > 0) {
                const printingChanges = {
                    new: changes["new"],
                    cancelled: changes["cancelled"],
                    table_name: this.pos.config.module_pos_restaurant
                        ? this.getTable()?.name
                        : false,
                    floor_name: this.pos.config.module_pos_restaurant
                        ? this.getTable()?.floor.name
                        : false,
                    name: this.name || "unknown order",
                    Client: Client || '',
                    trackingNumber: trackingNumber,
                    paymentname: paymentlines[0]?.name,
                    time: {
                        hours,
                        minutes,
                    },
                };
                const receipt = renderToElement("point_of_sale.OrderChangeReceipt", {
                    changes: printingChanges,
                });
                const result = await printer.printReceipt(receipt);
                if (!result.successful) {
                    isPrintSuccessful = false;
                }
            }
        }
        return isPrintSuccessful;
    },
});
