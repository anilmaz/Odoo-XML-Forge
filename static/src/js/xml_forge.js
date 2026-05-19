/** @odoo-module **/
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { Component, useState } from "@odoo/owl";

export class XMLForgeComponent extends Component {
    static template = "odoo_xml_forge.WorkspaceLayout";

    setup() {
        this.state = useState({
            fields: [
                { name: 'name', string: 'Name', widget: '' },
                { name: 'active', string: 'Active', widget: 'boolean_toggle' }
            ],
            generatedXML: '',
            newFieldName: '',
            newFieldString: '',
            selectedWidget: ''
        });
        this.triggerXMLGeneration();
    }

    addField() {
        if (!this.state.newFieldName) return;
        this.state.fields.push({
            name: this.state.newFieldName,
            string: this.state.newFieldString || this.state.newFieldName,
            widget: this.state.selectedWidget
        });
        // Reset control variables
        this.state.newFieldName = '';
        this.state.newFieldString = '';
        this.state.selectedWidget = '';
        this.triggerXMLGeneration();
    }

    async triggerXMLGeneration() {
        const result = await rpc("/odoo_xml_forge/generate_xml", {
            fields_list: this.state.fields
        });
        this.state.generatedXML = result.xml_code;
    }
}

// Map the workspace engine into Odoo 19 client actions
registry.category("actions").add("action_odoo_xml_forge", XMLForgeComponent);
