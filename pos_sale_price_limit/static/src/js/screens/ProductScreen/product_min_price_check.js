/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { _t, _lt } from "@web/core/l10n/translation";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { Order } from "@point_of_sale/app/store/models";

const _superPay = Order.prototype.pay;

const AUTO_FIX_TO_MIN = false;
const ENTERED_TXT = _t("Entered");
const MIN_LIMIT_TXT = _t("Min Limit");

function formatCurrency(amount, pos) {
    const currency = pos?.currency;
    if (!currency) return amount;

    const symbol = currency.symbol || "";
    const decimals = currency.decimals || 2;
    const formatted = amount.toFixed(decimals);

    return currency.position === "before"
        ? `${symbol} ${formatted}`
        : `${formatted} ${symbol}`;
}

patch(Order.prototype, {

    pay() {
        try {
            if (this.is_empty()) {
                return _superPay.apply(this, arguments);
            }

            const violations = [];
            const orderlines = this.get_orderlines() || [];

            for (const line of orderlines) {
                const product = line?.product;
                if (!product) continue;

                const minLimit = Number(product.pos_min_price_limit || 0);
                const unitPrice = Number(line.get_unit_price() || 0);
                console.log("➡️ Value Entered:", unitPrice);
                console.log("➡️ Product:", product.display_name);
                console.log("➡️ Min Price Limit:", minLimit);

                if (minLimit > 0 && unitPrice < minLimit) {
                    violations.push({
                        name: product.display_name || product.name || _t("Unknown Product"),
                        current: unitPrice,
                        min: minLimit,
                        line,
                    });
                }
            }

            if (violations.length) {
                if (AUTO_FIX_TO_MIN) {
                    for (const v of violations) {
                        v.line.set_unit_price(v.min);
                    }
                }

                const linesText = violations
                    .slice(0, 10)
                    .map(
                        (v, idx) =>
                            `${idx + 1}. ${v.name} → ${ENTERED_TXT}: ${formatCurrency(
                                v.current,
                                this.pos
                            )} | ${MIN_LIMIT_TXT}: ${formatCurrency(v.min, this.pos)}`
                    )
                    .join("\n");

                const bodyMsg = AUTO_FIX_TO_MIN
                    ? _t(
                          "Some lines were below the minimum allowed price. We've adjusted them to the minimum:\n\n%s",
                          linesText
                      )
                    : _t(
                          "The following Products have prices below the minimum allowed. Please correct them before proceeding:\n\n%s",
                          linesText
                      );

                const dialog = this.pos?.env?.services?.dialog;
                if (dialog) {
                    dialog.add(AlertDialog, {
                        title: AUTO_FIX_TO_MIN ? _t("Prices Adjusted") : _t("Price Error"),
                        body: bodyMsg,
                    });
                } else {
                    console.warn("[POS] Price violations:\n" + bodyMsg);
                }

                if (!AUTO_FIX_TO_MIN) {
                    return false;
                }
            }

            return _superPay.apply(this, arguments);
        } catch (err) {
            console.error("Error in patched Order.pay():", err);
            return _superPay.apply(this, arguments);
        }
    },
});
