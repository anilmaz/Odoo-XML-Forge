# Odoo XML Forge: View Architect & Generator 🛠️⚡

**Odoo XML Forge** is an interactive, native developer utility designed for **Odoo 19**. Built entirely on the modern **OWL (Odoo Web Library) framework**, it provides developers with a visual workbench to design view elements, preview structural layouts, and generate clean, error-free, Odoo 19-compliant XML code on-the-fly.

Stop fighting typos, missing closing tags, or broken indentations in your IDE. Forge your views visually, copy the immaculate XML syntax, and paste it directly into your module source code.

---

## 🚀 Core Features

- **Side-by-Side Workspace:** An interactive input control canvas on the left seamlessly rendering structured XML code on the right.
- **On-the-Fly Generation:** Native Odoo 19 RPC routing automatically builds and updates the abstract syntax tree as you design.
- **Smart Attribute Injection:** Easily map technical field parameters and assign modern Odoo 19 UI modifiers (`boolean_toggle`, `many2many_tags`, `monetary`, etc.) without typing them out.
- **Strict XML Formatting:** Generates clean, consistently indented `<form>`, `<sheet>`, and `<group>` structures to avoid brutal registry `ParseError` crashes on server initialization.

---

## 📦 Installation & Setup

1. **Clone/Download the Repository:**
   Drop the `odoo_xml_forge` folder directly into your Odoo 19 custom addons directory.

2. **Update the Addons List:**
   Activate **Developer Mode** in your Odoo instance, navigate to the **Apps** dashboard, and click **Update Apps List**.

3. **Install the Utility:**
   Search for `Odoo XML Forge` in the search bar and click **Activate**.

---

## 🛠️ How to Use Odoo XML Forge (Step-by-Step)

Once installed, a new app icon labeled **XML Forge** will appear directly on your main Odoo apps dashboard.

### Step 1: Launch the Workbench
Click the **XML Forge** app icon on your Odoo dashboard. This fires up the full-screen interactive OWL client action canvas.

### Step 2: Define Your Layout Elements
On the left-hand **Canvas Layout Controls** panel, input the field definitions your business logic requires:
- **Field Technical ID:** Type the exact database column string name (e.g., `x_maintenance_date`).
- **UI Display Label:** Input the user-friendly string label (e.g., `Scheduled Maintenance`).
- **UI Widget Modifier:** Use the dropdown menu to apply specialized rendering configurations, like transforming a standard checkbox into a sleek toggle layout.

### Step 3: Inject into the Canvas
Click the **Inject Element to Canvas** button. Your field will be added to the visual *Active Canvas Blueprint Stack* tracker below it.

### Step 4: Export Your Clean Code
Look at the right-hand panel—the system will instantly forge a beautifully formatted, indentation-perfect XML block wrapper. 

Select the text box, copy the generated code, and paste it directly into your custom model's structural view files inside your IDE (like PyCharm):

```xml
<form string="Forged View">
    <sheet>
        <group>
            <field name="x_maintenance_date" string="Scheduled Maintenance"/>
        </group>
    </sheet>
</form>
