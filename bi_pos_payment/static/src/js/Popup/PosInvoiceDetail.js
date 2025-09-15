/** @odoo-module **/

import { AbstractAwaitablePopup } from "@point_of_sale/app/popup/abstract_awaitable_popup";
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { ProductCard } from "@point_of_sale/app/generic_components/product_card/product_card";
import { useService } from "@web/core/utils/hooks";
import { ErrorPopup } from "@point_of_sale/app/errors/popups/error_popup";
import { _t } from "@web/core/l10n/translation";
import { RegisterInvoicePaymentPopupWidget } from "@bi_pos_payment/js/Popup/RegisterInvoicePaymentPopupWidget"

export class PosInvoiceDetail extends AbstractAwaitablePopup {
    static template = "bi_pos_payment.PosInvoiceDetail";

    setup() {
        super.setup();
        this.pos = usePos();
        this.popup = useService("popup");
        this.orm = useService("orm");
        this.partner = this.partner;
    }

    go_back_screen() {
		this.props.close({ confirmed: false});
		this.pos.showScreen('ProductScreen');
	}

	async register_payment() {
		var self = this;
		var invoice = this.props.order;
		this.props.close({ confirmed: false});
		this.popup.add(RegisterInvoicePaymentPopupWidget, {'invoice': this.props.order});
	}
}