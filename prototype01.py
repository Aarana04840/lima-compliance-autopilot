import streamlit as st
import pandas as pd

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Compliance Autopilot",
    page_icon="🏗️",
    layout="wide"
)

# =====================================================
# DESIGN
# =====================================================

st.markdown("""
<style>
    .stApp,
    [data-testid="stAppViewContainer"] {
        background-color: #F7F9F8;
        color: #203B31;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3 {
        color: #203B31;
        opacity: 1;
    }

    [data-testid="stMain"] p,
    [data-testid="stMain"] label,
    [data-testid="stMain"] [data-testid="stMarkdownContainer"],
    [data-testid="stMain"] [data-testid="stCaptionContainer"] {
        color: #40594D;
        opacity: 1;
    }

    [data-testid="stMain"] strong {
        color: #203B31;
    }

    .subtitle {
        color: #64766B !important;
        font-size: 16px;
    }

    [data-testid="stSidebar"] {
        background-color: #203B31;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        padding: 18px;
        border: 1px solid #E4EAE5;
        border-radius: 12px;
    }

    [data-testid="stMetric"] label,
    [data-testid="stMetricValue"],
    [data-testid="stMetricLabel"] {
        color: #203B31 !important;
        opacity: 1;
    }

    .info-card {
        background-color: #FFFFFF;
        color: #203B31 !important;
        padding: 20px;
        border: 1px solid #E4EAE5;
        border-radius: 12px;
    }

    .small-label {
        color: #64766B !important;
        font-size: 13px;
    }

    .big-number {
        color: #426B50 !important;
        font-size: 34px;
        font-weight: 700;
    }

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        background-color: #FFFFFF;
    }

    .stProgress > div > div > div > div {
        background-color: #548466;
    }
</style>
""", unsafe_allow_html=True)


# =====================================================
# ILLUSTRATIVE PROJECT DATA
# =====================================================

project_name = "Munich Residential Building"
framework = "DGNB"
project_stage = "Design"


# =====================================================
# SUSTAINABILITY REQUIREMENTS
# =====================================================

requirements = pd.DataFrame([
    ["Energy Efficiency", "Met",
     "Energy Performance Report",
     "Energy performance evidence is available."],

    ["Sustainable Materials", "Needs Review",
     "Environmental Product Declarations (EPDs)",
     "Environmental information for selected materials requires review."],

    ["Whole-Life Carbon", "Needs Review",
     "Whole-Life Carbon Assessment",
     "The project's whole-life carbon evidence requires further review."],

    ["Water Management", "Met",
     "Water Management Plan",
     "Supporting water management information is available."],

    ["Indoor Environmental Quality", "Missing Evidence",
     "Indoor Air Quality Report",
     "Supporting evidence has not yet been provided."],

    ["Resource Efficiency", "Met",
     "Resource Management Plan",
     "Resource management information is available."],

    ["Construction Waste", "Met",
     "Waste Management Plan",
     "Waste management documentation is available."],

    ["Building Adaptability", "Met",
     "Design Documentation",
     "Relevant design documentation is available."],

    ["Site Sustainability", "Met",
     "Site Assessment",
     "Site assessment information is available."],

    ["Circular Economy", "Needs Review",
     "Material Reuse Strategy",
     "Evidence of material reuse and circularity requires further review."],

    ["Energy Monitoring", "Met",
     "Energy Monitoring Concept",
     "The monitoring concept is available."],

    ["Environmental Impact", "Met",
     "Environmental Assessment",
     "Environmental assessment information is available."]
], columns=[
    "Requirement",
    "Status",
    "Supporting Evidence",
    "Assessment Notes"
])


# =====================================================
# PROJECT DOCUMENTATION
# =====================================================

documents = pd.DataFrame([
    ["Energy Performance Report", "Energy", "Available",
     "Energy Efficiency"],

    ["Water Management Plan", "Water", "Available",
     "Water Management"],

    ["Resource Management Plan", "Resources", "Available",
     "Resource Efficiency"],

    ["Waste Management Plan", "Waste", "Available",
     "Construction Waste"],

    ["Design Documentation", "Design", "Available",
     "Building Adaptability"],

    ["Site Assessment", "Site", "Available",
     "Site Sustainability"],

    ["Energy Monitoring Concept", "Energy", "Available",
     "Energy Monitoring"],

    ["Environmental Assessment", "Environment", "Available",
     "Environmental Impact"],

    ["Environmental Product Declarations (EPDs)", "Materials",
     "Missing", "Sustainable Materials"],

    ["Whole-Life Carbon Assessment", "Carbon", "Missing",
     "Whole-Life Carbon"],

    ["Indoor Air Quality Report", "Indoor Environment",
     "Missing", "Indoor Environmental Quality"],

    ["Material Reuse Strategy", "Circularity",
     "Missing", "Circular Economy"]
], columns=[
    "Document",
    "Category",
    "Status",
    "Related Requirement"
])


# =====================================================
# PROJECT PORTFOLIO
# =====================================================

projects = pd.DataFrame({
    "Project": [
        "Munich Residential Building",
        "Berlin Office Development",
        "Hamburg Green Housing",
        "Frankfurt Commercial Building"
    ],
    "Framework": ["DGNB", "QNG", "DGNB", "EPBD"],
    "Stage": ["Design", "Planning", "Construction", "Design"],
    "Status": [
        "In Review",
        "In Progress",
        "Needs Attention",
        "In Review"
    ]
})


# =====================================================
# CALCULATED SUMMARY
# =====================================================

met_count = (requirements["Status"] == "Met").sum()
review_count = (requirements["Status"] == "Needs Review").sum()
missing_count = (requirements["Status"] == "Missing Evidence").sum()

available_count = (documents["Status"] == "Available").sum()
missing_documents_count = (documents["Status"] == "Missing").sum()

document_coverage = available_count / len(documents)


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("## 🏗️ Compliance")
    st.markdown("**AUTOPILOT**")
    st.caption("Sustainable Construction")

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Dashboard",
            "Projects",
            "Compliance Checker",
            "Documentation",
            "Material Alternatives",
            "Reports"
        ]
    )

    st.divider()

    st.caption("LIMA · STARTUP LAUNCHPAD")
    st.caption("MODULE 04 · PROTOTYPE 01")


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.title("Project Compliance Overview")

    st.markdown(
        '<p class="subtitle">Monitor sustainability requirements '
        'and identify missing supporting documentation.</p>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("### Project Information")

    col1, col2, col3 = st.columns(3)

    col1.markdown("**Project Name**")
    col1.write(project_name)

    col2.markdown("**Assessment Framework**")
    col2.write(framework)

    col3.markdown("**Project Stage**")
    col3.write(project_stage)

    st.divider()

    st.markdown("### Sustainability Assessment")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Requirements Assessed", len(requirements))
    col2.metric("Requirements Met", int(met_count))
    col3.metric("Needs Review", int(review_count))
    col4.metric("Missing Evidence", int(missing_count))

    st.caption(
        f"Requirement status: {met_count} met · "
        f"{review_count} need review · "
        f"{missing_count} missing evidence."
    )

    st.write("")

    left, right = st.columns([1.5, 1])

    with left:

        st.markdown("### Requirement Overview")

        st.dataframe(
            requirements[["Requirement", "Status"]],
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Open Compliance Checker for a detailed assessment."
        )

    with right:

        st.markdown("### Documentation Status")

        st.markdown(f"""
        <div class="info-card">
            <div class="small-label">Documents available</div>
            <div class="big-number">
                {available_count} / {len(documents)}
            </div>
            <div class="small-label">
                {document_coverage:.0%} documentation availability
            </div>
            <br>
            <div>✓ {available_count} available</div>
            <div>✕ {missing_documents_count} missing</div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.progress(document_coverage)

        st.warning(
            f"{missing_documents_count} supporting documents are missing."
        )

    st.divider()

    st.markdown("### Items Requiring Attention")

    left, right = st.columns(2)

    with left:

        st.markdown("**Requirements to review**")

        for _, item in requirements[
            requirements["Status"] == "Needs Review"
        ].iterrows():

            st.warning(item["Requirement"])

        for _, item in requirements[
            requirements["Status"] == "Missing Evidence"
        ].iterrows():

            st.error(item["Requirement"])

    with right:

        st.markdown("**Missing documentation**")

        for _, item in documents[
            documents["Status"] == "Missing"
        ].iterrows():

            st.error(item["Document"])

    st.info(
        "Review outstanding requirements and collect the relevant "
        "supporting evidence before progressing with the project."
    )


# =====================================================
# PROJECTS
# =====================================================

elif page == "Projects":

    st.title("Construction Projects")

    st.markdown(
        '<p class="subtitle">Overview of construction projects '
        'under sustainability assessment.</p>',
        unsafe_allow_html=True
    )

    st.dataframe(
        projects,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Illustrative project portfolio. "
        "Project information is provided for demonstration purposes."
    )


# =====================================================
# COMPLIANCE CHECKER
# =====================================================

elif page == "Compliance Checker":

    st.title("Sustainability Compliance Checker")

    st.markdown(
        '<p class="subtitle">Review sustainability requirements '
        'and their supporting evidence for your construction project.</p>',
        unsafe_allow_html=True
    )

    st.markdown("### Project Assessment")

    col1, col2, col3 = st.columns(3)

    col1.info(f"**Project**\n\n{project_name}")
    col2.info(f"**Framework**\n\n{framework}")
    col3.info(f"**Project Stage**\n\n{project_stage}")

    st.divider()

    st.markdown("### Sustainability Requirements")

    st.caption(
        "Review the preliminary status of each sustainability requirement."
    )

    for _, item in requirements.iterrows():

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:

                st.markdown(f"**{item['Requirement']}**")

                st.caption(
                    f"Supporting evidence: {item['Supporting Evidence']}"
                )

                st.caption(item["Assessment Notes"])

            with col2:

                if item["Status"] == "Met":
                    st.success("Met")

                elif item["Status"] == "Needs Review":
                    st.warning("Needs Review")

                else:
                    st.error("Missing Evidence")

    st.divider()

    st.markdown("### Status Guide")

    col1, col2, col3 = st.columns(3)

    col1.success(
        "**Met**\n\nEvidence appears sufficient for this preliminary review."
    )

    col2.warning(
        "**Needs Review**\n\nFurther assessment is required."
    )

    col3.error(
        "**Missing Evidence**\n\nSupporting evidence has not been provided."
    )

    st.caption(
        "Illustrative assessment only. This does not constitute "
        "official DGNB certification or verification."
    )


# =====================================================
# DOCUMENTATION
# =====================================================

elif page == "Documentation":

    st.title("Documentation Centre")

    st.markdown(
        '<p class="subtitle">Track supporting documentation and '
        'identify evidence that may still be required.</p>',
        unsafe_allow_html=True
    )

    st.markdown("### Documentation Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Documents", len(documents))
    col2.metric("Available", int(available_count))
    col3.metric("Missing", int(missing_documents_count))

    st.progress(document_coverage)

    st.caption(
        f"{document_coverage:.0%} of illustrative supporting "
        "documentation is available."
    )

    st.divider()

    st.markdown("### Project Documentation")

    col1, col2 = st.columns(2)

    with col1:

        selected_status = st.selectbox(
            "Document Status",
            ["All Documents", "Available", "Missing"]
        )

    with col2:

        selected_category = st.selectbox(
            "Document Category",
            ["All Categories"] + sorted(documents["Category"].unique())
        )

    filtered_documents = documents.copy()

    if selected_status != "All Documents":

        filtered_documents = filtered_documents[
            filtered_documents["Status"] == selected_status
        ]

    if selected_category != "All Categories":

        filtered_documents = filtered_documents[
            filtered_documents["Category"] == selected_category
        ]

    st.dataframe(
        filtered_documents,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.markdown("### Outstanding Documentation")

    missing_documents = documents[
        documents["Status"] == "Missing"
    ]

    for _, item in missing_documents.iterrows():

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:

                st.markdown(f"**{item['Document']}**")
                st.caption(f"Category: {item['Category']}")

                st.caption(
                    f"Related requirement: {item['Related Requirement']}"
                )

            with col2:

                st.error("Missing")

    st.info(
        "This overview helps architects identify which supporting "
        "documents may need to be collected or reviewed."
    )


# =====================================================
# MATERIAL ALTERNATIVES
# =====================================================

elif page == "Material Alternatives":

    st.title("Material Assessment")

    st.markdown(
        '<p class="subtitle">Evaluate selected construction materials '
        'and explore potential sustainable alternatives.</p>',
        unsafe_allow_html=True
    )

    st.info(
        "Demonstration prototype: results use predefined illustrative "
        "data and rules. They are not verified technical assessments."
    )

    st.markdown("### 1. Project Context")

    col1, col2, col3 = st.columns(3)

    col1.info(f"**Project**\n\n{project_name}")
    col2.info(f"**Framework**\n\n{framework}")
    col3.info(f"**Stage**\n\n{project_stage}")

    st.divider()

    st.markdown("### 2. Enter Your Material List")

    st.write(
        "Select the materials currently considered for your project."
    )

    material_options = [
        "Conventional Concrete (CEM I)",
        "Mineral Wool Insulation",
        "Standard Double-Glazed Windows"
    ]

    selected_materials = st.multiselect(
        "Materials used in your project",
        options=material_options,
        default=["Conventional Concrete (CEM I)"],
        help="Select one or more materials to evaluate."
    )

    generate = st.button(
        "Generate Preliminary Assessment",
        type="primary",
        use_container_width=True
    )

    if generate:
        st.session_state["material_assessment_generated"] = True
        st.session_state["assessed_materials"] = selected_materials

    if st.session_state.get("material_assessment_generated", False):

        assessed_materials = st.session_state.get(
            "assessed_materials", []
        )

        if not assessed_materials:

            st.warning("Please select at least one material.")

        else:

            material_data = {
                "Conventional Concrete (CEM I)": {
                    "status": "Needs Review",
                    "evidence": (
                        "Material-specific EPD should be reviewed."
                    ),
                    "alternative": "Low-carbon Concrete",
                    "effect": (
                        "Potential reduction in embodied carbon. "
                        "The actual impact requires verified EPD data."
                    )
                },

                "Mineral Wool Insulation": {
                    "status": "Needs Review",
                    "evidence": (
                        "Environmental and technical product data "
                        "should be checked."
                    ),
                    "alternative": "Wood Fibre Insulation",
                    "effect": (
                        "Potential renewable-material alternative. "
                        "Thermal and fire performance must be verified."
                    )
                },

                "Standard Double-Glazed Windows": {
                    "status": "Missing Evidence",
                    "evidence": (
                        "Product-specific environmental documentation "
                        "has not been provided."
                    ),
                    "alternative": "High-performance Triple-Glazed Windows",
                    "effect": (
                        "Could improve thermal performance, but cost, "
                        "embodied carbon and project suitability require review."
                    )
                }
            }

            st.divider()

            st.markdown("### 3. Preliminary Assessment Report")

            met = 0
            review = 0
            missing = 0

            for material in assessed_materials:

                status = material_data[material]["status"]

                if status == "Met":
                    met += 1
                elif status == "Needs Review":
                    review += 1
                else:
                    missing += 1

            col1, col2, col3 = st.columns(3)

            col1.metric("Green · Met", met)
            col2.metric("Amber · Needs Review", review)
            col3.metric("Red · Missing Evidence", missing)

            for material in assessed_materials:

                details = material_data[material]

                with st.container(border=True):

                    st.markdown(f"**{material}**")

                    if details["status"] == "Met":
                        st.success("GREEN — Met")

                    elif details["status"] == "Needs Review":
                        st.warning("AMBER — Needs Review")

                    else:
                        st.error("RED — Missing Evidence")

                    st.caption(
                        f"Evidence: {details['evidence']}"
                    )

                    st.markdown("**Suggested material alternative**")

                    st.write(details["alternative"])

                    st.caption(
                        f"Potential effect: {details['effect']}"
                    )

            st.divider()

            st.markdown("### 4. Assessment Summary")

            if missing > 0:

                st.error(
                    "Some selected materials require additional "
                    "supporting documentation."
                )

            elif review > 0:

                st.warning(
                    "Some selected materials require further review "
                    "before a decision can be made."
                )

            else:

                st.success(
                    "No outstanding issues were identified in "
                    "this illustrative assessment."
                )

            st.caption(
                "All statuses, alternatives and effects are illustrative. "
                "Real assessments would require verified EPDs, product "
                "specifications, project requirements and cost information. "
                "This prototype does not provide official certification "
                "or engineering approval."
            )

    st.divider()

    st.markdown("### Evaluation Criteria")

    st.write(
        "The proposed assessment considers the following factors:"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Environmental considerations**")

        st.checkbox(
            "Embodied carbon",
            value=True,
            disabled=True
        )

        st.checkbox(
            "Recycled or renewable content",
            value=True,
            disabled=True
        )

        st.checkbox(
            "Environmental Product Declarations",
            value=True,
            disabled=True
        )

    with col2:

        st.markdown("**Project considerations**")

        st.checkbox(
            "Technical performance",
            value=True,
            disabled=True
        )

        st.checkbox(
            "Construction requirements",
            value=True,
            disabled=True
        )

        st.checkbox(
            "Material costs",
            value=True,
            disabled=True
        )


# =====================================================
# REPORTS
# =====================================================

elif page == "Reports":

    st.title("Compliance Reports")

    st.markdown(
        '<p class="subtitle">Project sustainability assessment '
        'and supporting documentation summary.</p>',
        unsafe_allow_html=True
    )

    st.markdown("### Project Assessment Summary")

    st.markdown(f"**Project:** {project_name}")
    st.markdown(f"**Framework:** {framework}")
    st.markdown(f"**Project Stage:** {project_stage}")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.markdown("### Requirement Status")

        st.metric("Requirements Met", int(met_count))
        st.metric("Needs Review", int(review_count))
        st.metric("Missing Evidence", int(missing_count))

    with right:

        st.markdown("### Documentation Status")

        st.metric(
            "Documents Available",
            f"{available_count} / {len(documents)}"
        )

        st.metric(
            "Documents Missing",
            int(missing_documents_count)
        )

        st.progress(document_coverage)

    st.divider()

    st.markdown("### Key Findings")

    st.warning(
        f"{review_count} sustainability requirements require further review."
    )

    st.error(
        f"{missing_documents_count} supporting documents are currently "
        "missing from the illustrative project file."
    )

    st.caption(
        "Conceptual report preview. No official assessment "
        "or certification report is generated."
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "COMPLIANCE AUTOPILOT · LIMA · MODULE 04 · PROTOTYPE 01"
)

st.caption(
    "All project information, assessment statuses, material options "
    "and documentation records are illustrative and created "
    "for prototype testing."
)
