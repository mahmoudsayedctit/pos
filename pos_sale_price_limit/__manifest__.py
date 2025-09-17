# -*- coding: utf-8 -*-
{
    "name": "Pos Sale Price Limit",
    "summary": "Enforce per-product minimum sale price in Point of Sale with real-time checks and optional auto-fix.",
    "description": """
Control and enforce a minimum allowed sale price per product inside Odoo Point of Sale.

Key Features
- Adds “POS Min Price Limit” on Product/Product Template.
- On Pay: validates each order line and blocks payment if unit price is below the limit; shows a popup listing violating lines (entered vs. minimum).
- Optional auto-correction to the minimum (toggle AUTO_FIX_TO_MIN in the JS patch).
- Works with product variants (related field) and POS pricelists.
- Field is loaded to POS cache via _loader_params_product_product for offline use.
=============================================================================================
Usage
1) Open a product and set the “POS Min Price Limit”.
2) Reload the POS session.
3) If a cashier sells below the limit, a popup appears (or the price is auto-adjusted if enabled).
==============================================================================================
Notes
- Comparison is against the POS unit price before taxes.
- Set 0/empty to disable the limit for a product.
""",
    "author": "CTIT, M7HAM6D",
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'product', 'point_of_sale'],

    # always loaded
    'data': [
        'views/product.xml',
    ],
    "assets": {
        'point_of_sale._assets_pos': [
            "pos_sale_price_limit/static/src/js/screens/ProductScreen/product_min_price_check.js",
        ],
    },
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
