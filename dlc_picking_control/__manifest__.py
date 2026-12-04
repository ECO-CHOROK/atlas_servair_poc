{
    'name': 'DLC Picking Control',
    'version': '18.0.1.0.0',
    'summary': 'Optional expired-lot blocking per inventory operation type',
    'category': 'Inventory/Inventory',
    'depends': ['stock', 'product_expiry', 'stock_barcode'],
    'data': [
        'views/stock_location_views.xml',
        'views/stock_picking_type_views.xml',
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
