# -*- coding: utf-8 -*-
{
    'name': 'Odoo XML Forge: View Architect & Generator',
    'version': '19.0.1.0.0',
    'summary': 'Interactive visual workbench to forge, preview, and generate Odoo 19 XML views on-the-fly.',
    'category': 'Developer Tools',
    'author': 'Anil Mahadev',
    'depends': ['web', 'base'],
    'data': [
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'odoo_xml_forge/static/src/xml/xml_forge_view.xml',
            'odoo_xml_forge/static/src/js/xml_forge.js',
        ],
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}