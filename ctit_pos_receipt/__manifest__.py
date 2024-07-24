# -*- coding: utf-8 -*-
{
    'name': "ctit_pos_receipt",

    'summary': """
        Short (1 phrase/line) summary of the module's purpose, used as
        subtitle on modules listing or apps.openerp.com""",

    'description': """
        Long description of module's purpose
    """,

    'author': "My Company",
    'website': "http://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','web', 'point_of_sale','l10n_gcc_pos','l10n_sa_pos','pos_restaurant',],
    'assets': {
        'point_of_sale._assets_pos': [
            '/ctit_pos_receipt/static/src/pos_store.js',
            '/ctit_pos_receipt/static/src/pos_order.xml',
            '/ctit_pos_receipt/static/src/pos_kitchen.xml',
        ]
    },

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        # 'views/views.xml',
        'views/templates.xml',
    ],

    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
