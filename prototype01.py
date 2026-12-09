import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="LIMA | Compliance Autopilot",
    page_icon="🏗️",
    layout="wide"
)

# ---------------------------------------------------------
# DESIGN
# ---------------------------------------------------------
st.markdown("""
<style>
.stApp {background:#F7F9F8;color:#203B31}
.block-container {padding-top:2rem;padding-bottom:3rem}
[data-testid="stSidebar"] {background:#203B31}
[data-testid="stSidebar"] * {color:white!important}
[data-testid="stMetric"] {
    background:white;border:1px solid #E4EAE5;
    padding:16px;border-radius:12px
}
[data-testid="stMetric"] label,
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {color:#203B31!important}
.subtitle {color:#64766B;font-size:15px}
div.stButton > button[kind="primary"] {
    background:#315D49;border-color:#315D49;color:white
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# SHARED ILLUSTRATIVE PROJECT DATA
# All sections use the same project and records.
# ---------------------------------------------------------
PROJECT = {
    "name": "Munich Residential Building",
    "framework": "DGNB",
    "stage": "Design"
}

requirements = pd.DataFrame([
    ["Energy Efficiency", "Met", "Energy Performance Report",
     "Energy performance evidence is available."],
    ["Sustainable Materials", "Needs Review",
     "Environmental Product Declarations (EPDs)",
     "Environmental information for selected materials requires review."],
    ["Whole-Life Carbon", "Needs Review", "Whole-Life Carbon Assessment",
     "Whole-life carbon evidence requires further review."],
    ["Water Management", "Met", "Water Management Plan",
     "Supporting water management information is available."],
    ["Indoor Environmental Quality", "Missing Evidence",
     "Indoor Air Quality Report",
     "Supporting evidence has not yet been provided."],
    ["Resource Efficiency", "Met", "Resource Management Plan",
     "Resource management information is available."],
    ["Construction Waste", "Met", "Waste Management Plan",
     "Waste management documentation is available."],
    ["Building Adaptability", "Met", "Design Documentation",
     "Relevant design documentation is available."],
    ["Site Sustainability", "Met", "Site Assessment",
     "Site assessment information is available."],
    ["Circular Economy", "Needs Review", "Material Reuse Strategy",
     "Evidence of material reuse requires further review."],
    ["Energy Monitoring", "Met", "Energy Monitoring Concept",
     "The monitoring concept is available."],
    ["Environmental Impact", "Met", "Environmental Assessment",
     "Environmental assessment information is available."]
], columns=["Requirement", "Status", "Supporting Evidence", "Assessment Notes"])

documents = pd.DataFrame([
    ["Energy Performance Report", "Energy", "Available", "Energy Efficiency"],
    ["Water Management Plan", "Water", "Available", "Water Management"],
    ["Resource Management Plan", "Resources", "Available", "Resource Efficiency"],
    ["Waste Management Plan", "Waste", "Available", "Construction Waste"],
    ["Design Documentation", "Design", "Available", "Building Adaptability"],
    ["Site Assessment", "Site", "Available", "Site Sustainability"],
    ["Energy Monitoring Concept", "Energy", "Available", "Energy Monitoring"],
    ["Environmental Assessment", "Environment", "Available", "Environmental Impact"],
    ["Environmental Product Declarations (EPDs)", "Materials", "Missing", "Sustainable Materials"],
    ["Whole-Life Carbon Assessment", "Carbon", "Missing", "Whole-Life Carbon"],
    ["Indoor Air Quality Report", "Indoor Environment", "Missing", "Indoor Environmental Quality"],
    ["Material Reuse Strategy", "Circularity", "Missing", "Circular Economy"]
], columns=["Document", "Category", "Status", "Related Requirement"])

projects = pd.DataFrame([
    ["Munich Residential Building", "DGNB", "Design", "In Review"],
    ["Berlin Office Development", "QNG", "Planning", "In Progress"],
    ["Hamburg Green Housing", "DGNB", "Construction", "Needs Attention"],
    ["Frankfurt Commercial Building", "EPBD", "Design", "In Review"]
], columns=["Project", "Framework", "Stage", "Status"])

# Illustrative relationships between materials, requirements and evidence.
material_catalog = {
    "Conventional Concrete (CEM I)": {
        "category": "Concrete",
        "requirement": "Sustainable Materials",
        "document": "Environmental Product Declarations (EPDs)",
        "alternative": "Low-carbon Concrete",
        "reason": "A lower-carbon alternative could be explored, subject to verified EPD and technical data."
    },
    "Mineral Wool Insulation": {
        "category": "Insulation",
        "requirement": "Sustainable Materials",
        "document": "Environmental Product Declarations (EPDs)",
        "alternative": "Wood Fibre Insulation",
        "reason": "A renewable-material alternative could be explored, subject to thermal, fire and moisture-performance checks."
    },
    "Standard Double-Glazed Windows": {
        "category": "Windows",
        "requirement": "Energy Efficiency",
        "document": "Energy Performance Report",
        "alternative": "High-performance Triple-Glazed Windows",
        "reason": "A higher-performance option could be explored, subject to project-specific energy, cost and technical checks."
    },
    "Conventional Flooring": {
        "category": "Flooring",
        "requirement": "Circular Economy",
        "document": "Material Reuse Strategy",
        "alternative": "Recycled-content Flooring",
        "reason": "A recycled-content option could be explored, subject to product composition and technical verification."
    }
}

# Fictional supplier data for testing the willingness-to-pay assumption.
# All prices, CO2 values, suppliers and delivery estimates are illustrative.
supplier_data = pd.DataFrame([
    ["Low-carbon Concrete", "GreenBuild Materials", "€142 / m³", "180 kg CO₂ / m³", "2–3 weeks", "EPD available", "To be reviewed"],
    ["Low-carbon Concrete", "EcoConcrete GmbH", "€158 / m³", "145 kg CO₂ / m³", "3–4 weeks", "EPD available", "To be reviewed"],
    ["Low-carbon Concrete", "EcoMaterials", "€151 / m³", "160 kg CO₂ / m³", "2 weeks", "EPD available", "To be reviewed"],
    ["Wood Fibre Insulation", "NaturDämm", "€34 / m²", "Low (illustrative)", "1–2 weeks", "EPD available", "To be reviewed"],
    ["Wood Fibre Insulation", "BioBuild Supply", "€39 / m²", "Very low (illustrative)", "2–3 weeks", "EPD available", "To be reviewed"],
    ["Wood Fibre Insulation", "EcoPanel GmbH", "€36 / m²", "Low (illustrative)", "2 weeks", "EPD available", "To be reviewed"],
    ["Triple-Glazed Windows", "Alpine Window Co.", "€420 / unit", "Low (illustrative)", "5–6 weeks", "Technical data available", "To be reviewed"],
    ["Triple-Glazed Windows", "NordFenster", "€465 / unit", "Very low (illustrative)", "4–5 weeks", "Technical data available", "To be reviewed"],
    ["Triple-Glazed Windows", "EcoWindow GmbH", "€445 / unit", "Low (illustrative)", "4 weeks", "Technical data available", "To be reviewed"],
], columns=[
    "Material", "Illustrative Supplier", "Illustrative Price",
    "CO₂ Profile", "Estimated Delivery", "Documentation", "Technical Check"
])

# ---------------------------------------------------------
# COUNTS USED ACROSS THE APP
# ---------------------------------------------------------
met_count = int((requirements.Status == "Met").sum())
review_count = int((requirements.Status == "Needs Review").sum())
missing_count = int((requirements.Status == "Missing Evidence").sum())
available_count = int((documents.Status == "Available").sum())
missing_documents_count = int((documents.Status == "Missing").sum())
document_coverage = available_count / len(documents)

# Session state for user-entered materials and assessment results.
if "custom_materials" not in st.session_state:
    st.session_state.custom_materials = []

if "assessment_results" not in st.session_state:
    st.session_state.assessment_results = None

if "supplier_material" not in st.session_state:
    st.session_state.supplier_material = "Low-carbon Concrete"

# ---------------------------------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("## 🏗️ LIMA")
    st.markdown("**COMPLIANCE AUTOPILOT**")
    st.caption("Sustainable Construction")
    st.divider()
    page = st.radio(
        "WORKSPACE",
        [
            "Dashboard",
            "Projects",
            "Compliance Checker",
            "Documentation",
            "Material Assessment",
            "Supplier Comparison",
            "Decision Reports",
            "Reports"
        ]
    )
    st.divider()
    st.caption("LIMA · STARTUP LAUNCHPAD")
    st.caption("MODULE 04 · INTEGRATED PROTOTYPE")

# ---------------------------------------------------------
# DASHBOARD
# ---------------------------------------------------------
if page == "Dashboard":
    st.title("Project Compliance Overview")
    st.markdown(
        '<p class="subtitle">Monitor sustainability requirements, '
        'evaluate material choices and identify missing evidence.</p>',
        unsafe_allow_html=True
    )

    st.markdown("### Project Information")
    a, b, c = st.columns(3)
    a.write(f"**Project Name**\n\n{PROJECT['name']}")
    b.write(f"**Assessment Framework**\n\n{PROJECT['framework']}")
    c.write(f"**Project Stage**\n\n{PROJECT['stage']}")

    st.divider()
    st.markdown("### Sustainability Assessment")
    a, b, c, d = st.columns(4)
    a.metric("Requirements Assessed", len(requirements))
    b.metric("Requirements Met", met_count)
    c.metric("Needs Review", review_count)
    d.metric("Missing Evidence", missing_count)

    left, right = st.columns([1.5, 1])
    with left:
        st.markdown("### Requirement Overview")
        st.dataframe(
            requirements[["Requirement", "Status"]],
            use_container_width=True,
            hide_index=True
        )
    with right:
        st.markdown("### Documentation Status")
        st.metric("Documents Available", f"{available_count} / {len(documents)}")
        st.progress(document_coverage)
        st.caption(f"{document_coverage:.0%} documentation availability")
        st.warning(f"{missing_documents_count} supporting documents are missing.")

    st.divider()
    left, right = st.columns(2)
    with left:
        st.markdown("### Requirements Requiring Attention")
        for _, r in requirements[requirements.Status != "Met"].iterrows():
            if r.Status == "Needs Review":
                st.warning(r.Requirement)
            else:
                st.error(r.Requirement)
    with right:
        st.markdown("### Missing Documentation")
        for name in documents[documents.Status == "Missing"].Document:
            st.error(name)

# ---------------------------------------------------------
# PROJECTS
# ---------------------------------------------------------
elif page == "Projects":
    st.title("Construction Projects")
    st.markdown(
        '<p class="subtitle">Overview of construction projects under sustainability assessment.</p>',
        unsafe_allow_html=True
    )
    st.dataframe(projects, use_container_width=True, hide_index=True)
    st.info("Illustrative project portfolio. Project information is provided for demonstration purposes.")

# ---------------------------------------------------------
# COMPLIANCE CHECKER
# ---------------------------------------------------------
elif page == "Compliance Checker":
    st.title("Sustainability Compliance Checker")
    st.markdown(
        '<p class="subtitle">Review sustainability requirements and their supporting evidence.</p>',
        unsafe_allow_html=True
    )
    a, b, c = st.columns(3)
    a.info(f"**Project**\n\n{PROJECT['name']}")
    b.info(f"**Framework**\n\n{PROJECT['framework']}")
    c.info(f"**Stage**\n\n{PROJECT['stage']}")
    st.divider()

    for _, r in requirements.iterrows():
        with st.container(border=True):
            left, right = st.columns([3, 1])
            with left:
                st.markdown(f"**{r.Requirement}**")
                st.caption(f"Supporting evidence: {r['Supporting Evidence']}")
                st.caption(r["Assessment Notes"])
            with right:
                if r.Status == "Met":
                    st.success("Met")
                elif r.Status == "Needs Review":
                    st.warning("Needs Review")
                else:
                    st.error("Missing Evidence")
    st.caption("Illustrative assessment only. This is not an official DGNB assessment or certification.")

# ---------------------------------------------------------
# DOCUMENTATION
# ---------------------------------------------------------
elif page == "Documentation":
    st.title("Documentation Centre")
    st.markdown(
        '<p class="subtitle">Track supporting documentation and identify evidence that may still be required.</p>',
        unsafe_allow_html=True
    )
    a, b, c = st.columns(3)
    a.metric("Total Documents", len(documents))
    b.metric("Available", available_count)
    c.metric("Missing", missing_documents_count)
    st.progress(document_coverage)
    st.caption(f"{document_coverage:.0%} of illustrative supporting documentation is available.")

    st.divider()
    a, b = st.columns(2)
    status_filter = a.selectbox("Document Status", ["All Documents", "Available", "Missing"])
    category_filter = b.selectbox(
        "Document Category",
        ["All Categories"] + sorted(documents.Category.unique())
    )
    filtered = documents.copy()
    if status_filter != "All Documents":
        filtered = filtered[filtered.Status == status_filter]
    if category_filter != "All Categories":
        filtered = filtered[filtered.Category == category_filter]
    st.dataframe(filtered, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown("### Outstanding Documentation")
    for _, r in documents[documents.Status == "Missing"].iterrows():
        with st.container(border=True):
            st.markdown(f"**{r.Document}**")
            st.caption(f"Related requirement: {r['Related Requirement']}")
            st.error("Missing")

# ---------------------------------------------------------
# ASSUMPTION 1 — DESIRABILITY: MATERIAL ASSESSMENT
# ---------------------------------------------------------
elif page == "Material Assessment":
    st.title("Material Assessment")
    st.markdown(
        '<p class="subtitle">Explore sustainable material choices and identify '
        'requirements or supporting evidence that may need attention.</p>',
        unsafe_allow_html=True
    )
    st.info(
        "Prototype for Assumption 1 — Desirability. Participants can enter materials "
        "and explore a preliminary assessment. Results use illustrative data and predefined relationships."
    )

    a, b, c = st.columns(3)
    a.info(f"**Project**\n\n{PROJECT['name']}")
    b.info(f"**Framework**\n\n{PROJECT['framework']}")
    c.info(f"**Stage**\n\n{PROJECT['stage']}")

    st.divider()
    st.markdown("### 1. Add materials to your project")
    st.write("Choose from the example materials or add a material of your own.")

    available_materials = list(material_catalog.keys())
    selected_existing = st.multiselect(
        "Select materials",
        available_materials,
        default=["Conventional Concrete (CEM I)"],
        key="existing_material_selection"
    )

    with st.expander("＋ Add a material not listed above"):
        with st.form("add_material_form", clear_on_submit=True):
            new_name = st.text_input("Material name", placeholder="e.g. Recycled steel")
            new_category = st.selectbox(
                "Material category",
                ["Concrete", "Insulation", "Windows", "Flooring", "Steel", "Timber", "Other"]
            )
            epd_status = st.selectbox(
                "Do you have an Environmental Product Declaration (EPD)?",
                ["Yes", "No", "Not sure"]
            )
            submitted = st.form_submit_button("Add material")
            if submitted:
                if new_name.strip():
                    st.session_state.custom_materials.append({
                        "name": new_name.strip(),
                        "category": new_category,
                        "epd": epd_status
                    })
                    st.success(f"{new_name.strip()} added to your project.")
                else:
                    st.warning("Please enter a material name.")

    if st.session_state.custom_materials:
        st.markdown("#### Materials added by the participant")
        custom_df = pd.DataFrame(st.session_state.custom_materials)
        custom_df.columns = ["Material", "Category", "EPD Availability"]
        st.dataframe(custom_df, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown("### 2. Generate a preliminary assessment")
    if st.button("Generate Preliminary Assessment", type="primary", use_container_width=True):
        st.session_state.assessment_results = {
            "selected": selected_existing.copy(),
            "custom": st.session_state.custom_materials.copy()
        }

    if st.session_state.assessment_results is not None:
        result_data = st.session_state.assessment_results
        assessed = result_data["selected"]
        custom_assessed = result_data["custom"]

        st.markdown("### 3. Preliminary Assessment Report")
        if not assessed and not custom_assessed:
            st.warning("Add or select at least one material, then generate the assessment.")
        else:
            report_rows = []

            for material in assessed:
                link = material_catalog[material]
                req = requirements[requirements.Requirement == link["requirement"]]
                doc = documents[documents.Document == link["document"]]
                req_status = req.iloc[0].Status if not req.empty else "Not assessed"
                doc_status = doc.iloc[0].Status if not doc.empty else "Not recorded"

                if req_status == "Missing Evidence" or doc_status == "Missing":
                    overall = "Missing Evidence"
                elif req_status == "Needs Review":
                    overall = "Needs Review"
                elif req_status == "Met" and doc_status == "Available":
                    overall = "Met"
                else:
                    overall = "Needs Review"

                report_rows.append({
                    "Material": material,
                    "Related Requirement": link["requirement"],
                    "Requirement Status": req_status,
                    "Supporting Document": link["document"],
                    "Document Status": doc_status,
                    "Overall Status": overall
                })

            for item in custom_assessed:
                if item["epd"] == "No":
                    overall = "Missing Evidence"
                    doc_status = "Not provided"
                elif item["epd"] == "Not sure":
                    overall = "Needs Review"
                    doc_status = "To be confirmed"
                else:
                    overall = "Needs Review"
                    doc_status = "EPD stated as available; verification required"

                report_rows.append({
                    "Material": item["name"],
                    "Related Requirement": "Sustainable Materials",
                    "Requirement Status": "Needs Review",
                    "Supporting Document": "Environmental Product Declaration (EPD)",
                    "Document Status": doc_status,
                    "Overall Status": overall
                })

            report = pd.DataFrame(report_rows)
            green = int((report["Overall Status"] == "Met").sum())
            amber = int((report["Overall Status"] == "Needs Review").sum())
            red = int((report["Overall Status"] == "Missing Evidence").sum())

            a, b, c = st.columns(3)
            a.metric("Green · Met", green)
            b.metric("Amber · Needs Review", amber)
            c.metric("Red · Missing Evidence", red)

            st.markdown("#### Assessment overview")
            st.dataframe(report, use_container_width=True, hide_index=True)

            st.markdown("#### Material-by-material findings")
            for material in assessed:
                link = material_catalog[material]
                row = report[report.Material == material].iloc[0]
                with st.container(border=True):
                    st.markdown(f"**{material}**")
                    if row["Overall Status"] == "Met":
                        st.success("GREEN — Met in this illustrative project record")
                    elif row["Overall Status"] == "Needs Review":
                        st.warning("AMBER — Needs Review")
                    else:
                        st.error("RED — Missing Evidence")
                    st.write(f"**Related requirement:** {link['requirement']} — {row['Requirement Status']}")
                    st.write(f"**Supporting document:** {link['document']} — {row['Document Status']}")
                    st.markdown("**Potential alternative to explore**")
                    st.write(link["alternative"])
                    st.caption(link["reason"])

            for item in custom_assessed:
                row = report[report.Material == item["name"]].iloc[0]
                with st.container(border=True):
                    st.markdown(f"**{item['name']}**")
                    if row["Overall Status"] == "Missing Evidence":
                        st.error("RED — EPD information has not been provided")
                    else:
                        st.warning("AMBER — Further review required")
                    st.write(f"**Category:** {item['category']}")
                    st.write(f"**EPD information:** {item['epd']}")
                    st.caption(
                        "This user-entered material is not linked to a verified product database. "
                        "Technical and environmental information must be checked."
                    )

            st.caption(
                "This report uses illustrative project records and predefined relationships. "
                "It is not an official compliance, engineering, environmental or certification assessment."
            )

    st.divider()
    st.markdown("### Evaluation Criteria")
    a, b = st.columns(2)
    with a:
        st.markdown("**Environmental considerations**")
        st.checkbox("Embodied carbon", value=True, disabled=True)
        st.checkbox("Recycled or renewable content", value=True, disabled=True)
        st.checkbox("Environmental Product Declarations", value=True, disabled=True)
    with b:
        st.markdown("**Project considerations**")
        st.checkbox("Technical performance", value=True, disabled=True)
        st.checkbox("Construction requirements", value=True, disabled=True)
        st.checkbox("Material costs", value=True, disabled=True)

# ---------------------------------------------------------
# ASSUMPTION 2 — WILLINGNESS TO PAY: SUPPLIER COMPARISON
# ---------------------------------------------------------
elif page == "Supplier Comparison":
    st.title("Sustainable Material Supplier Comparison")
    st.markdown(
        '<p class="subtitle">Compare sustainable material options across price, '
        'environmental information, technical suitability and delivery considerations.</p>',
        unsafe_allow_html=True
    )
    st.info(
        "Prototype for Assumption 2 — Willingness to Pay. Supplier names, prices, CO₂ "
        "values and delivery estimates are fictional examples created for user testing."
    )

    material_choice = st.selectbox(
        "Choose a material to compare",
        sorted(supplier_data.Material.unique()),
        key="supplier_material_choice"
    )
    comparison = supplier_data[supplier_data.Material == material_choice].copy()

    st.markdown("### Supplier options")
    st.dataframe(comparison, use_container_width=True, hide_index=True)

    st.caption(
        "Illustrative comparison only. Supplier details, prices, environmental values "
        "and delivery estimates are not real quotations or verified product data."
    )

    st.divider()
    st.markdown("### Technical & Approval Check")
    st.write(
        "Review the preliminary information below before considering a material for the project."
    )

    selected_supplier = st.selectbox(
        "Select a supplier option",
        comparison["Illustrative Supplier"].tolist(),
        key="selected_supplier_for_check"
    )
    selected_row = comparison[
        comparison["Illustrative Supplier"] == selected_supplier
    ].iloc[0]

    check_col1, check_col2, check_col3 = st.columns(3)
    with check_col1:
        st.markdown("**Technical requirements**")
        st.warning("To be reviewed")
    with check_col2:
        st.markdown("**Supporting documentation**")
        if "available" in str(selected_row["Documentation"]).lower():
            st.success(str(selected_row["Documentation"]))
        else:
            st.warning(str(selected_row["Documentation"]))
    with check_col3:
        st.markdown("**Project suitability**")
        st.info("Preliminary review required")

    approval_status = st.selectbox(
        "Preliminary approval check",
        ["Pending technical review", "Suitable for further consideration", "Not suitable for this project"],
        key="supplier_approval_status"
    )
    st.caption(
        "This is a user-led preliminary check, not an engineering approval or certification."
    )

    st.divider()
    st.markdown("### Request Binding Offer")
    st.write(
        "Would you like to proceed with this supplier based on the information shown?"
    )
    if st.button("Request binding offer", type="primary", key="request_binding_offer"):
        st.session_state["binding_offer_requested"] = {
            "material": material_choice,
            "supplier": selected_supplier
        }
        st.success(
            f"Your request for {selected_supplier} has been prepared. "
            "This is a demonstration only; no actual supplier request has been sent."
        )

    st.divider()
    st.markdown("### What matters most to your project?")
    priority = st.radio(
        "Select your main purchasing priority",
        ["Lowest price", "Lower environmental impact", "Faster delivery", "Complete documentation"],
        horizontal=True
    )
    st.write(f"**Selected priority:** {priority}")

    st.divider()
    st.markdown("### Business Value & Willingness to Pay")
    st.write(
        "A comparison tool could help project teams evaluate sustainable alternatives, "
        "review supplier information and reduce the effort involved in checking documentation."
    )

    value_rating = st.slider(
        "How useful would this supplier comparison be for your organisation?",
        min_value=1,
        max_value=5,
        value=3,
        help="1 = Not useful, 5 = Very useful"
    )

    current_process = st.text_area(
        "How does your organisation currently compare sustainable materials and check compliance documentation?",
        placeholder="Describe your current process..."
    )

    existing_costs = st.radio(
        "Does your organisation currently spend money or employee time on these activities?",
        ["Yes", "No", "Not sure"],
        horizontal=True
    )

    willingness = st.radio(
        "Would your organisation consider paying for a tool that provides this type of comparison?",
        ["Yes", "Maybe", "No"],
        horizontal=True
    )

    potential_budget = st.selectbox(
        "What annual budget could your organisation consider for a tool like Compliance Autopilot?",
        [
            "No budget / Would not pay",
            "Less than €500 per year",
            "€500–€1,000 per year",
            "€1,000–€5,000 per year",
            "More than €5,000 per year",
            "Not sure"
        ]
    )

    replacement_process = st.text_area(
        "Which existing costs or processes could this solution replace or reduce?",
        placeholder="For example: manual supplier research, documentation checks, external consultancy..."
    )

    reason = st.text_area(
        "What would make this tool valuable enough for your organisation to pay for?",
        placeholder="Tell us what information or functionality would be most valuable..."
    )

    if st.button("Save feedback", type="primary", key="save_supplier_feedback"):
        st.session_state["supplier_feedback"] = {
            "material": material_choice,
            "supplier": selected_supplier,
            "approval_check": approval_status,
            "priority": priority,
            "usefulness": value_rating,
            "current_process": current_process,
            "existing_costs": existing_costs,
            "willingness": willingness,
            "potential_budget": potential_budget,
            "replacement_process": replacement_process,
            "reason": reason
        }
        st.success(
            "Feedback recorded in this prototype session. "
            "It is not stored in a permanent database."
        )

    st.caption(
        "Testing interface only. Feedback is held temporarily in the current app session; "
        "it is not sent to a database. All supplier and commercial information is illustrative."
    )

# ---------------------------------------------------------
# ASSUMPTION 3 — DECISION INFLUENCE: A/B REPORTS
# ---------------------------------------------------------
elif page == "Decision Reports":
    st.title("Sustainable Material Decision Reports")
    st.markdown(
        '<p class="subtitle">Compare how environmental-only information and '
        'combined environmental, financial and compliance information may influence '
        'a developer’s decision to approve a sustainable material.</p>',
        unsafe_allow_html=True
    )
    st.info(
        "Prototype for Assumption 3 — Decision Influence. Participants compare two "
        "versions of a material decision report. The examples are illustrative and "
        "do not represent verified project outcomes."
    )

    material_for_report = st.selectbox(
        "Material option",
        ["Low-carbon Concrete", "Wood Fibre Insulation", "High-performance Triple-Glazed Windows"],
        key="decision_report_material"
    )

    st.divider()
    st.markdown("### Compare the two decision reports")
    col_a, col_b = st.columns(2)

    with col_a:
        with st.container(border=True):
            st.markdown("### Report A")
            st.markdown("**Environmental benefits only**")
            st.markdown(f"**Material option:** {material_for_report}")
            st.divider()
            st.markdown("**Environmental performance**")
            st.write("• Potential reduction in environmental impact compared with a conventional alternative.")
            st.write("• Environmental Product Declaration (EPD) can provide product-level environmental information.")
            st.write("• Supports the project's sustainability objectives.")
            st.divider()
            st.markdown("**Information provided**")
            st.write("Environmental benefits and product information.")
            st.success("Focus: environmental performance")

    with col_b:
        with st.container(border=True):
            st.markdown("### Report B")
            st.markdown("**Environmental + financial + compliance information**")
            st.markdown(f"**Material option:** {material_for_report}")
            st.divider()
            st.markdown("**Environmental performance**")
            st.write("• Potential environmental benefits and product documentation.")
            st.divider()
            st.markdown("**Financial considerations**")
            st.write("• Initial purchase cost compared with the conventional alternative.")
            st.write("• Potential maintenance, replacement and whole-life cost considerations.")
            st.divider()
            st.markdown("**Certification and funding considerations**")
            st.write("• Relevant DGNB or QNG criteria to investigate for the project.")
            st.write("• Potential funding programmes and eligibility conditions to verify.")
            st.divider()
            st.markdown("**Technical considerations**")
            st.write("• Technical suitability and project requirements still need to be checked.")
            st.success("Focus: whole-project decision information")

    st.caption(
        "Both reports are conceptual examples. No actual emissions savings, prices, "
        "lifecycle costs, certification outcomes or funding eligibility are calculated "
        "or guaranteed. The information shown in Report B represents categories of "
        "information a future version of the tool could provide."
    )

    st.divider()
    st.markdown("### Decision feedback")
    st.write(
        "Imagine you are responsible for approving this material for the construction project."
    )

    decision_role = st.selectbox(
        "Which role best describes your perspective?",
        ["Property developer", "Construction company", "Architect", "Property manager", "Other"],
        key="decision_role"
    )

    preferred_report = st.radio(
        "After comparing both reports, which would be more useful when deciding whether to approve the material?",
        [
            "Report A — Environmental benefits only",
            "Report B — Environmental, financial and compliance information",
            "Neither report"
        ],
        key="preferred_decision_report"
    )

    influence = st.radio(
        "Would the additional financial and compliance information in Report B influence your approval decision?",
        ["Yes", "Maybe", "No"],
        horizontal=True,
        key="decision_influence"
    )

    most_influential = st.multiselect(
        "Which additional information would matter most to your decision?",
        [
            "Initial material cost",
            "Whole-life costs (maintenance and replacement)",
            "Potential certification contribution (e.g. DGNB or QNG)",
            "Potential funding opportunities and eligibility",
            "Technical suitability",
            "Environmental performance"
        ],
        key="decision_information_priorities"
    )

    explanation = st.text_area(
        "Why would this information influence your decision? What would you still need to know before approving the material?",
        placeholder="Explain which information would help you make or justify the approval decision...",
        key="decision_explanation"
    )

    if st.button("Submit decision feedback", type="primary"):
        st.session_state["decision_feedback"] = {
            "material": material_for_report,
            "role": decision_role,
            "preferred_report": preferred_report,
            "influence": influence,
            "most_influential": most_influential,
            "explanation": explanation
        }
        st.success(
            "Decision feedback recorded in this prototype session. "
            "It is not stored in a permanent database."
        )

    st.caption(
        "Testing interface only. Feedback is held temporarily in the current app session "
        "and is not sent to a database."
    )

# ---------------------------------------------------------
# REPORTS
# ---------------------------------------------------------
elif page == "Reports":
    st.title("Compliance Reports")
    st.markdown(
        '<p class="subtitle">Project sustainability assessment and supporting documentation summary.</p>',
        unsafe_allow_html=True
    )
    st.markdown(f"**Project:** {PROJECT['name']}")
    st.markdown(f"**Framework:** {PROJECT['framework']}")
    st.markdown(f"**Project Stage:** {PROJECT['stage']}")

    st.divider()
    left, right = st.columns(2)
    with left:
        st.markdown("### Requirement Status")
        st.metric("Requirements Met", met_count)
        st.metric("Needs Review", review_count)
        st.metric("Missing Evidence", missing_count)
    with right:
        st.markdown("### Documentation Status")
        st.metric("Documents Available", f"{available_count} / {len(documents)}")
        st.metric("Documents Missing", missing_documents_count)
        st.progress(document_coverage)

    st.divider()
    st.markdown("### Key Findings")
    st.warning(f"{review_count} sustainability requirements require further review.")
    st.error(f"{missing_documents_count} supporting documents are missing from the illustrative project file.")
    st.caption("Conceptual report preview. No official assessment or certification report is generated.")

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.divider()
st.caption("LIMA · COMPLIANCE AUTOPILOT · MODULE 04 · INTEGRATED PROTOTYPE")
st.caption(
    "All project information, supplier details, prices, statuses, documents and material "
    "relationships are illustrative and created for prototype testing."
)
