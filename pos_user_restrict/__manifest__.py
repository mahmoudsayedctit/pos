{
    'name': 'Restriction of POS User',
    'version': '17.0.1.0.0',
    'category': 'Point of Sale',
    'author': 'CTIT, M7HAM6D',
    'summary': 'Only allowed points of sale for POS users',
    'images': ['static/description/banner.png', 'static/description/icon.png'],
    'depends': [
        'point_of_sale',
        'bi_branch_pos',
    ],
    'data': [
        'security/pos_user_restrict_security.xml',
        # 'security/ir.model.access.csv',
        'views/res_users_views.xml',
    ],
    'demo': [
        'demo/point_of_sale_demo.xml',
        'demo/res_users_demo.xml',
    ],
    'application': False,
    'installable': True,
    'auto_install': False,
}
