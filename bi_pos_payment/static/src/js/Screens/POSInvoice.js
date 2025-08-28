/** @odoo-module */

import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { useAsyncLockedMethod } from "@point_of_sale/app/utils/hooks";
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { Component} from "@odoo/owl";

export class POSInvoice extends Component {
    static template = "bi_pos_payment.POSInvoice";

    setup() {
        this.pos = usePos();
    }

    get highlight() {
        return this.props.order !== this.props.selectedPosOrder ? '' : 'highlight';
    }
}

registry.category("pos_screens").add("POSInvoice", POSInvoice);
