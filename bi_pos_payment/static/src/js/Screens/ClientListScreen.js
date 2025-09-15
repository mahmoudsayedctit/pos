/** @odoo-module */

import { PartnerListScreen } from "@point_of_sale/app/screens/partner_list/partner_list";
import { PartnerLine } from "@point_of_sale/app/screens/partner_list/partner_line/partner_line";
import { patch } from "@web/core/utils/patch";
import { Component, onMounted, useExternalListener, useState } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { RegisterPaymentPopupWidget } from "@bi_pos_payment/js/Popup/RegisterPaymentPopupWidget";
import { usePos } from "@point_of_sale/app/store/pos_hook";

patch(PartnerListScreen.prototype, {
	setup() {
        super.setup();
        this.popup = useService("popup");
	},

	registerPayment(partner){
		this.popup.add(RegisterPaymentPopupWidget, {'partner': partner});
	}
});

patch(PartnerLine.prototype, {
	setup() {
        super.setup();
        this.pos = usePos();
	},
});