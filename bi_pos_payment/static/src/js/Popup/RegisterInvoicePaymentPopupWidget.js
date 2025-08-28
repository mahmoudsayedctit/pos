/** @odoo-module **/

import { AbstractAwaitablePopup } from "@point_of_sale/app/popup/abstract_awaitable_popup";
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { ProductCard } from "@point_of_sale/app/generic_components/product_card/product_card";
import { useService } from "@web/core/utils/hooks";
import { ErrorPopup } from "@point_of_sale/app/errors/popups/error_popup";
import { _t } from "@web/core/l10n/translation";

export class RegisterInvoicePaymentPopupWidget extends AbstractAwaitablePopup {
    static template = "bi_pos_payment.RegisterInvoicePaymentPopupWidget";

    setup() {
        super.setup();
        this.pos = usePos();
        this.popup = useService("popup");
        this.orm = useService("orm");
        this.invoice = this.props.invoice;
    }

    cancel() {
        this.props.close({ confirmed: false});
    }

    async register_payment() {
		var self = this;
		var invoice = this.invoice;
		var partner = invoice.partner_id[0];
		var payment_type = $('#payment_type1').val();
		var entered_amount = $("#entered_amount1").val();
		var entered_note = $("#entered_note1").val();
		let rpc_result = false;

		if (invoice['amount_residual'] >= entered_amount){
			rpc_result = self.orm.call(
				'pos.create.customer.payment',
				'create_customer_payment_inv',
				[partner ? partner : 0, partner ? partner : 0, payment_type, entered_amount, invoice, entered_note],
				
			).then(function(output) {
				alert('Payment has been Registered for this Invoice !!!!');
				self.props.close({ confirmed: false});
				self.pos.showScreen('ProductScreen');
			});

			
		}else{
			self.popup.add(ErrorPopup, {
				'title': _t('Amount Error'),
				'body': _t('Entered amount is larger then due amount. please enter valid amount'),
			});
		}

	}
}