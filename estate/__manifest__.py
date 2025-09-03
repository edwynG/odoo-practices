{
    'name': 'Estate Management',
    'version': '1.0',
    'category': 'Real Estate',
    'summary': 'Manage properties, listings, and clients',
    'description': """
        This module provides functionalities to manage real estate properties,
        including property listings, client management, and sales tracking.
    """,
    'depends': [
        'base',
    ],
    'application': True,
    'data': [
        'views/estate_property_offer.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_views.xml',
        'views/estate_menus.xml',
        'security/ir.model.access.csv',
    ],
} # pyright: ignore[reportUnusedExpression]