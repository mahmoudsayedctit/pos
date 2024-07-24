/** @odoo-module */

import { ReceiptScreen } from "@point_of_sale/app/screens/receipt_screen/receipt_screen";
import { patch } from "@web/core/utils/patch";
import { onWillStart } from "@odoo/owl";


patch(ReceiptScreen.prototype, {
    setup() {
        super.setup();
        onWillStart(async () => {
           var self = this;
           if (!this.pos.config.iface_print_auto){
              await self.handleAutoPrintChanges();
           }
        });
    },

   async printReceiptAndKitchen(){
        await this.printReceipt();
        await this.PrintChanges();
   },

   async handleAutoPrintChanges() {
        if (this.pos.config.kitchen_print_auto){
            await  this.PrintChanges()
        }
   },

   async PrintChanges() {
        let order = this.pos.get_order();
        const isPrintSuccessful = await order.printChanges(false);
        console.log('isPrintSuccessful',isPrintSuccessful)
   }

});
