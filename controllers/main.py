  # -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request

class XMLForgeController(http.Controller):

    @http.route('/odoo_xml_forge/generate_xml', type='json', auth='user', methods=['POST'])
    def generate_xml_from_layout(self, fields_list):
        """Compiles an array of structured grid elements into an optimized Odoo 19 form view layout."""
        xml_lines = [
            '<form string="Forged View">',
            '    <sheet>',
            '        <group>'
        ]
        
        for field in fields_list:
            # Clean technical names to ensure strict XML compliance
            field_name = field.get('name', 'new_field').lower().strip().replace(' ', '_')
            field_string = field.get('string', 'New Field').strip()
            field_widget = field.get('widget', '')
            
            widget_attr = f' widget="{field_widget}"' if field_widget else ''
            xml_lines.append(f'            <field name="{field_name}" string="{field_string}"{widget_attr}/>')
            
        xml_lines.extend([
            '        </group>',
            '    </sheet>',
            '</form>'
        ])
        
        return {"xml_code": "\n".join(xml_lines)}
