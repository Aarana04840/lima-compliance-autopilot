import streamlit as st
import pandas as pd

st.set_page_config(page_title="Compliance Autopilot", page_icon="🏗️", layout="wide")

st.markdown("""
<style>
.stApp {background:#F7F9F8;color:#203B31}
.block-container {padding-top:2rem;padding-bottom:3rem}
[data-testid="stSidebar"] {background:#203B31}
[data-testid="stSidebar"] * {color:white!important}
[data-testid="stMetric"] {background:white;border:1px solid #E4EAE5;padding:16px;border-radius:12px}
[data-testid="stMetric"] label,[data-testid="stMetricValue"],[data-testid="stMetricLabel"] {color:#203B31!important}
.subtitle {color:#64766B;font-size:15px}
</style>
""", unsafe_allow_html=True)

# SHARED PROJECT DATA: every section reads these same records.
PROJECT = {"name":"Munich Residential Building","framework":"DGNB","stage":"Design"}

requirements = pd.DataFrame([
["Energy Efficiency","Met","Energy Performance Report","Energy performance evidence is available."],
["Sustainable Materials","Needs Review","Environmental Product Declarations (EPDs)","Environmental information for selected materials requires review."],
["Whole-Life Carbon","Needs Review","Whole-Life Carbon Assessment","Whole-life carbon evidence requires further review."],
["Water Management","Met","Water Management Plan","Supporting water management information is available."],
["Indoor Environmental Quality","Missing Evidence","Indoor Air Quality Report","Supporting evidence has not yet been provided."],
["Resource Efficiency","Met","Resource Management Plan","Resource management information is available."],
["Construction Waste","Met","Waste Management Plan","Waste management documentation is available."],
["Building Adaptability","Met","Design Documentation","Relevant design documentation is available."],
["Site Sustainability","Met","Site Assessment","Site assessment information is available."],
["Circular Economy","Needs Review","Material Reuse Strategy","Evidence of material reuse requires further review."],
["Energy Monitoring","Met","Energy Monitoring Concept","The monitoring concept is available."],
["Environmental Impact","Met","Environmental Assessment","Environmental assessment information is available."]
],columns=["Requirement","Status","Supporting Evidence","Assessment Notes"])

documents = pd.DataFrame([
["Energy Performance Report","Energy","Available","Energy Efficiency"],
["Water Management Plan","Water","Available","Water Management"],
["Resource Management Plan","Resources","Available","Resource Efficiency"],
["Waste Management Plan","Waste","Available","Construction Waste"],
["Design Documentation","Design","Available","Building Adaptability"],
["Site Assessment","Site","Available","Site Sustainability"],
["Energy Monitoring Concept","Energy","Available","Energy Monitoring"],
["Environmental Assessment","Environment","Available","Environmental Impact"],
["Environmental Product Declarations (EPDs)","Materials","Missing","Sustainable Materials"],
["Whole-Life Carbon Assessment","Carbon","Missing","Whole-Life Carbon"],
["Indoor Air Quality Report","Indoor Environment","Missing","Indoor Environmental Quality"],
["Material Reuse Strategy","Circularity","Missing","Circular Economy"]
],columns=["Document","Category","Status","Related Requirement"])

projects = pd.DataFrame([
["Munich Residential Building","DGNB","Design","In Review"],
["Berlin Office Development","QNG","Planning","In Progress"],
["Hamburg Green Housing","DGNB","Construction","Needs Attention"],
["Frankfurt Commercial Building","EPBD","Design","In Review"]
],columns=["Project","Framework","Stage","Status"])

# Illustrative links between material, requirement, and supporting document.
material_catalog = {
"Conventional Concrete (CEM I)":{
"requirement":"Sustainable Materials","document":"Environmental Product Declarations (EPDs)",
"alternative":"Low-carbon Concrete",
"reason":"A lower-carbon alternative could be explored, subject to verified EPD and technical data."},
"Mineral Wool Insulation":{
"requirement":"Sustainable Materials","document":"Environmental Product Declarations (EPDs)",
"alternative":"Wood Fibre Insulation",
"reason":"A renewable-material alternative could be explored, subject to thermal, fire and moisture-performance checks."},
"Standard Double-Glazed Windows":{
"requirement":"Energy Efficiency","document":"Energy Performance Report",
"alternative":"High-performance Triple-Glazed Windows",
"reason":"A higher-performance option could be explored, subject to project-specific energy, cost and technical checks."},
"Conventional Flooring":{
"requirement":"Circular Economy","document":"Material Reuse Strategy",
"alternative":"Recycled-content Flooring",
"reason":"A recycled-content option could be explored, subject to product composition and technical verification."}
}

met_count = int((requirements.Status=="Met").sum())
review_count = int((requirements.Status=="Needs Review").sum())
missing_count = int((requirements.Status=="Missing Evidence").sum())
available_count = int((documents.Status=="Available").sum())
missing_documents_count = int((documents.Status=="Missing").sum())
document_coverage = available_count / len(documents)

with st.sidebar:
    st.markdown("## 🏗️ Compliance")
    st.markdown("**AUTOPILOT**")
    st.caption("Sustainable Construction")
    st.divider()
    page = st.radio("WORKSPACE",["Dashboard","Projects","Compliance Checker","Documentation","Material Alternatives","Reports"])
    st.divider()
    st.caption("LIMA · STARTUP LAUNCHPAD")
    st.caption("MODULE 04 · PROTOTYPE 01")

if page == "Dashboard":
    st.title("Project Compliance Overview")
    st.markdown('<p class="subtitle">Monitor sustainability requirements and identify missing supporting documentation.</p>',unsafe_allow_html=True)
    st.markdown("### Project Information")
    a,b,c=st.columns(3)
    a.write(f"**Project Name**\n\n{PROJECT['name']}")
    b.write(f"**Assessment Framework**\n\n{PROJECT['framework']}")
    c.write(f"**Project Stage**\n\n{PROJECT['stage']}")
    st.divider()
    st.markdown("### Sustainability Assessment")
    a,b,c,d=st.columns(4)
    a.metric("Requirements Assessed",len(requirements))
    b.metric("Requirements Met",met_count)
    c.metric("Needs Review",review_count)
    d.metric("Missing Evidence",missing_count)
    left,right=st.columns([1.5,1])
    with left:
        st.markdown("### Requirement Overview")
        st.dataframe(requirements[["Requirement","Status"]],use_container_width=True,hide_index=True)
    with right:
        st.markdown("### Documentation Status")
        st.metric("Documents Available",f"{available_count} / {len(documents)}")
        st.progress(document_coverage)
        st.caption(f"{document_coverage:.0%} documentation availability")
        st.warning(f"{missing_documents_count} supporting documents are missing.")
    st.divider()
    left,right=st.columns(2)
    with left:
        st.markdown("### Requirements Requiring Attention")
        for _,r in requirements[requirements.Status!="Met"].iterrows():
            if r.Status == "Needs Review":
                st.warning(r.Requirement)
            else:
                st.error(r.Requirement)
    with right:
        st.markdown("### Missing Documentation")
        for name in documents[documents.Status=="Missing"].Document:
            st.error(name)

elif page == "Projects":
    st.title("Construction Projects")
    st.markdown('<p class="subtitle">Overview of construction projects under sustainability assessment.</p>',unsafe_allow_html=True)
    st.dataframe(projects,use_container_width=True,hide_index=True)
    st.info("Illustrative project portfolio. Project information is provided for demonstration purposes.")

elif page == "Compliance Checker":
    st.title("Sustainability Compliance Checker")
    st.markdown('<p class="subtitle">Review sustainability requirements and their supporting evidence.</p>',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.info(f"**Project**\n\n{PROJECT['name']}")
    b.info(f"**Framework**\n\n{PROJECT['framework']}")
    c.info(f"**Stage**\n\n{PROJECT['stage']}")
    st.divider()
    for _,r in requirements.iterrows():
        with st.container(border=True):
            left,right=st.columns([3,1])
            with left:
                st.markdown(f"**{r.Requirement}**")
                st.caption(f"Supporting evidence: {r['Supporting Evidence']}")
                st.caption(r["Assessment Notes"])
            with right:
                if r.Status=="Met": st.success("Met")
                elif r.Status=="Needs Review": st.warning("Needs Review")
                else: st.error("Missing Evidence")
    st.caption("Illustrative assessment only. This is not an official DGNB assessment or certification.")

elif page == "Documentation":
    st.title("Documentation Centre")
    st.markdown('<p class="subtitle">Track supporting documentation and identify evidence that may still be required.</p>',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.metric("Total Documents",len(documents))
    b.metric("Available",available_count)
    c.metric("Missing",missing_documents_count)
    st.progress(document_coverage)
    st.caption(f"{document_coverage:.0%} of illustrative supporting documentation is available.")
    st.divider()
    a,b=st.columns(2)
    status_filter=a.selectbox("Document Status",["All Documents","Available","Missing"])
    category_filter=b.selectbox("Document Category",["All Categories"]+sorted(documents.Category.unique()))
    filtered=documents.copy()
    if status_filter!="All Documents": filtered=filtered[filtered.Status==status_filter]
    if category_filter!="All Categories": filtered=filtered[filtered.Category==category_filter]
    st.dataframe(filtered,use_container_width=True,hide_index=True)
    st.divider()
    st.markdown("### Outstanding Documentation")
    for _,r in documents[documents.Status=="Missing"].iterrows():
        with st.container(border=True):
            st.markdown(f"**{r.Document}**")
            st.caption(f"Related requirement: {r['Related Requirement']}")
            st.error("Missing")

elif page == "Material Alternatives":
    st.title("Material Assessment")
    st.markdown('<p class="subtitle">Explore material options and generate a preliminary assessment using the project requirements and documentation records.</p>',unsafe_allow_html=True)
    st.info("Demonstration prototype: results use shared illustrative project data and predefined relationships. This is not an official compliance, engineering or environmental assessment.")
    a,b,c=st.columns(3)
    a.info(f"**Project**\n\n{PROJECT['name']}")
    b.info(f"**Framework**\n\n{PROJECT['framework']}")
    c.info(f"**Stage**\n\n{PROJECT['stage']}")
    st.divider()
    st.markdown("### 1. Select materials in your project")
    selected=st.multiselect("Materials to assess",list(material_catalog.keys()),default=["Conventional Concrete (CEM I)"])
    if st.button("Generate Preliminary Assessment",type="primary",use_container_width=True):
        st.session_state["assessment_materials"]=selected
        st.session_state["assessment_generated"]=True
    if st.session_state.get("assessment_generated",False):
        assessed=st.session_state.get("assessment_materials",[])
        st.divider()
        st.markdown("### 2. Preliminary Assessment Report")
        if not assessed:
            st.warning("Select at least one material and generate the assessment.")
        else:
            rows=[]
            for material in assessed:
                link=material_catalog[material]
                req=requirements[requirements.Requirement==link["requirement"]]
                doc=documents[documents.Document==link["document"]]
                req_status=req.iloc[0].Status if not req.empty else "Not assessed"
                doc_status=doc.iloc[0].Status if not doc.empty else "Not recorded"
                if req_status=="Missing Evidence" or doc_status=="Missing":
                    overall="Missing Evidence"
                elif req_status=="Needs Review":
                    overall="Needs Review"
                elif req_status=="Met" and doc_status=="Available":
                    overall="Met"
                else:
                    overall="Needs Review"
                rows.append({"Material":material,"Related Requirement":link["requirement"],
                "Requirement Status":req_status,"Supporting Document":link["document"],
                "Document Status":doc_status,"Overall Status":overall})
            report=pd.DataFrame(rows)
            green=int((report["Overall Status"]=="Met").sum())
            amber=int((report["Overall Status"]=="Needs Review").sum())
            red=int((report["Overall Status"]=="Missing Evidence").sum())
            a,b,c=st.columns(3)
            a.metric("Green · Met",green)
            b.metric("Amber · Needs Review",amber)
            c.metric("Red · Missing Evidence",red)
            st.markdown("#### Connected project information")
            st.dataframe(report,use_container_width=True,hide_index=True)
            st.markdown("#### Material-by-material findings")
            for material in assessed:
                link=material_catalog[material]
                row=report[report.Material==material].iloc[0]
                with st.container(border=True):
                    st.markdown(f"**{material}**")
                    if row["Overall Status"]=="Met": st.success("GREEN — Met in this illustrative project record")
                    elif row["Overall Status"]=="Needs Review": st.warning("AMBER — Needs Review")
                    else: st.error("RED — Missing Evidence")
                    st.write(f"**Related requirement:** {link['requirement']} — {row['Requirement Status']}")
                    st.write(f"**Supporting document:** {link['document']} — {row['Document Status']}")
                    if row["Document Status"]=="Missing":
                        st.error(f"The project record shows that **{link['document']}** is missing.")
                    elif row["Document Status"]=="Available":
                        st.success(f"The project record shows that **{link['document']}** is available.")
                    st.markdown("**Potential alternative to explore**")
                    st.write(link["alternative"])
                    st.caption(link["reason"])
            st.caption("This report reads the same requirement and document records displayed in Compliance Checker and Documentation. Material relationships and alternatives are predefined illustrative examples. An available document does not by itself prove technical or environmental compliance.")
    st.divider()
    st.markdown("### Evaluation Criteria")
    a,b=st.columns(2)
    with a:
        st.markdown("**Environmental considerations**")
        st.checkbox("Embodied carbon",value=True,disabled=True)
        st.checkbox("Recycled or renewable content",value=True,disabled=True)
        st.checkbox("Environmental Product Declarations",value=True,disabled=True)
    with b:
        st.markdown("**Project considerations**")
        st.checkbox("Technical performance",value=True,disabled=True)
        st.checkbox("Construction requirements",value=True,disabled=True)
        st.checkbox("Material costs",value=True,disabled=True)

elif page == "Reports":
    st.title("Compliance Reports")
    st.markdown('<p class="subtitle">Project sustainability assessment and supporting documentation summary.</p>',unsafe_allow_html=True)
    st.markdown(f"**Project:** {PROJECT['name']}")
    st.markdown(f"**Framework:** {PROJECT['framework']}")
    st.markdown(f"**Project Stage:** {PROJECT['stage']}")
    st.divider()
    left,right=st.columns(2)
    with left:
        st.markdown("### Requirement Status")
        st.metric("Requirements Met",met_count)
        st.metric("Needs Review",review_count)
        st.metric("Missing Evidence",missing_count)
    with right:
        st.markdown("### Documentation Status")
        st.metric("Documents Available",f"{available_count} / {len(documents)}")
        st.metric("Documents Missing",missing_documents_count)
        st.progress(document_coverage)
    st.divider()
    st.markdown("### Key Findings")
    st.warning(f"{review_count} sustainability requirements require further review.")
    st.error(f"{missing_documents_count} supporting documents are missing from the illustrative project file.")
    st.caption("Conceptual report preview. No official assessment or certification report is generated.")

st.divider()
st.caption("COMPLIANCE AUTOPILOT · LIMA · MODULE 04 · PROTOTYPE 01")
st.caption("All project information, statuses, documents and material relationships are illustrative and created for prototype testing.")
