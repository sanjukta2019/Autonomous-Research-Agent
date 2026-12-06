import traceback
import streamlit as st
from agents.evaluator import evaluate_research
from agents.researcher import conduct_research
from agents.extractor import extract_research
from agents.comparator import compare_research
from agents.reporter import generate_report


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Autonomous Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

.main-title {
    font-size: 2.3rem;
    font-weight: 750;
    letter-spacing: -1px;
}

.subtitle {
    color: #8993A4;
    font-size: 1rem;
    margin-bottom: 1.5rem;
}

div[data-testid="stMetric"] {
    background-color: rgba(128,128,128,0.08);
    padding: 18px;
    border-radius: 12px;
    border: 1px solid rgba(128,128,128,0.15);
}

div[data-testid="stMetricLabel"] {
    font-weight: 600;
}

.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 45px;
}

div[data-testid="stExpander"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "research_data" not in st.session_state:
    st.session_state.research_data = None

if "research_error" not in st.session_state:
    st.session_state.research_error = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("Research Agent")

    st.caption("Autonomous AI Research Platform")

    st.divider()

    st.subheader("About")

    st.write(
        "An AI-powered research system that autonomously "
        "collects information, extracts findings, compares "
        "evidence and generates structured reports."
    )

    st.divider()

    st.subheader("Technology")

    st.markdown("""
    - Python
    - Google Gemini
    - Tavily Search
    - Streamlit
    """)

    st.divider()

    st.subheader("Research Workflow")

    workflow = [
        "Research Planning",
        "Source Collection",
        "Research Analysis",
        "Finding Extraction",
        "Evidence Comparison",
        "Report Generation"
    ]

    for index, step in enumerate(workflow, start=1):
        st.write(f"{index}. {step}")

    if st.button("Clear Previous Results", use_container_width=True):
        st.session_state.research_data = None
        st.session_state.research_error = None
        st.rerun()


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">Autonomous Research Agent</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent research. Evidence-based insights. '
    'Automated reporting.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# RESEARCH INPUT
# --------------------------------------------------

st.subheader("Start New Research")

with st.form("research_form"):

    topic = st.text_area(
        "Research Topic",
        placeholder=(
            "Example: Benefits and risks of AI agents in business"
        ),
        height=110
    )

    start_button = st.form_submit_button(
        "Start Autonomous Research",
        type="primary",
        use_container_width=True
    )


# --------------------------------------------------
# RESEARCH EXECUTION
# --------------------------------------------------

if start_button:

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        st.session_state.research_data = None
        st.session_state.research_error = None

        try:

            with st.status(
                "Autonomous research in progress...",
                expanded=True
            ) as status:

                # STEP 1: RESEARCH

                st.write("Step 1: Collecting research sources")

                research_result = conduct_research(topic)

                if not research_result.get("success"):
                    raise RuntimeError(
                        research_result.get("error", "Research failed.")
                    )

                # STEP 2: EXTRACTION

                st.write("Step 2: Extracting structured findings")

                extraction_result = extract_research(research_result)

                if not extraction_result.get("success"):
                    raise RuntimeError(
                        extraction_result.get("error", "Extraction failed.")
                    )

                # STEP 3: COMPARISON

                st.write("Step 3: Comparing evidence across sources")

                comparison_result = compare_research(extraction_result)

                if not comparison_result.get("success"):
                    raise RuntimeError(
                        comparison_result.get("error", "Comparison failed.")
                    )

                # STEP 4: REPORT GENERATION

                st.write("Step 4: Generating final research report")

                report_result = generate_report(
                    topic,
                    research_result,
                    extraction_result,
                    comparison_result
                )

                # if not report_result.get("success"):
                #     raise RuntimeError(
                #         report_result.get("error", "Report generation failed.")
                #     )

                if not report_result.get("success"):
                    raise RuntimeError(
                        report_result.get("error", "Report generation failed.")
                    )

                # STEP 5: RESEARCH QUALITY EVALUATION

                st.write("Step 5: Evaluating research quality")

                evaluation_result = None

                try:
                    evaluation_result = evaluate_research(
                        research_result,
                        extraction_result,
                        comparison_result,
                        report_result
                    )

                    if evaluation_result.get("success"):
                        st.write("Research quality evaluation completed.")
                    else:
                        st.warning(
                            "Research evaluation could not be completed: "
                            f"{evaluation_result.get('error', 'Unknown error')}"
                        )

                except Exception as evaluation_error:
                    evaluation_result = {
                        "success": False,
                        "topic": topic,
                        "evaluation": None,
                        "citation_audit": None,
                        "error": str(evaluation_error)
                    }

                    st.warning(
                        f"Research evaluation failed: {evaluation_error}"
                    )

                

                # SAVE RESULTS

                st.session_state.research_data = {
                    "topic": topic,
                    "research": research_result,
                    "extraction": extraction_result,
                    "comparison": comparison_result,
                    "report": report_result,
                    "evaluation": evaluation_result
                }

                status.update(
                    label="Research completed successfully!",
                    state="complete",
                    expanded=False
                )

        except Exception as error:

            st.session_state.research_error = str(error)
            st.session_state.research_traceback = traceback.format_exc()



# --------------------------------------------------
# ERROR DISPLAY
# --------------------------------------------------

if st.session_state.research_error:

    st.error(
        f"Research pipeline failed: "
        f"{st.session_state.research_error}"
    )

    with st.expander("Technical Error Details"):

        st.code(
            st.session_state.get(
                "research_traceback",
                "No traceback available."
            )
        )


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

if st.session_state.research_data:

    data = st.session_state.research_data

    research_result = data["research"]
    extraction_result = data["extraction"]
    comparison_result = data["comparison"]
    report_result = data["report"]

    extraction = extraction_result.get("extraction", {})
    comparison = comparison_result.get("comparison", {})

    sources = research_result.get("sources", [])

    findings = extraction.get("key_findings", [])
    benefits = extraction.get("business_benefits", [])
    risks = extraction.get("business_risks", [])

    agreements = comparison.get("agreements", [])
    disagreements = comparison.get("disagreements", [])

    total_findings = (
        len(findings)
        + len(benefits)
        + len(risks)
    )

    report = report_result.get("report", "")

    st.success("Your research report is ready!")

    st.divider()

    # RESEARCH OVERVIEW

    st.subheader("Research Overview")

    st.caption(f"Research Topic: {data['topic']}")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Sources", len(sources))

    with col2:
        st.metric("Key Findings", total_findings)

    with col3:
        st.metric("Agreements", len(agreements))

    with col4:
        st.metric("Disagreements", len(disagreements))

    st.divider()

    # RESULT TABS

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Research Sources",
        "Research Findings",
        "Evidence Comparison",
        "Final Report",
        "Research Evaluation"
    ])

    # --------------------------------------------------
    # TAB 1: SOURCES
    # --------------------------------------------------

    with tab1:

        st.subheader("Collected Research Sources")

        st.caption(f"{len(sources)} sources collected")

        for index, source in enumerate(sources, start=1):

            title = source.get("title", f"Source {index}")

            with st.expander(f"{index}. {title}"):

                st.write(
                    source.get("content", "No content available.")
                )

                if source.get("url"):
                    st.link_button(
                        "Open Original Source",
                        source["url"]
                    )

                st.caption(
                    f"Content source: "
                    f"{source.get('content_source', 'Unknown')}"
                )

    # --------------------------------------------------
    # TAB 2: FINDINGS
    # --------------------------------------------------

    with tab2:

        st.subheader("Structured Research Findings")

        st.markdown("### Key Findings")

        for index, item in enumerate(findings, start=1):

            with st.expander(
                item.get("finding", f"Finding {index}")
            ):

                st.write(item.get("evidence", ""))

                st.caption(
                    "Sources: "
                    + ", ".join(item.get("source_references", []))
                )

        st.markdown("### Business Benefits")

        for item in benefits:

            st.markdown(
                f"**{item.get('benefit', 'Benefit')}**"
            )

            st.write(item.get("explanation", ""))

            st.caption(
                "Sources: "
                + ", ".join(item.get("source_references", []))
            )

        st.markdown("### Business Risks")

        for item in risks:

            st.markdown(
                f"**{item.get('risk', 'Risk')}**"
            )

            st.write(item.get("explanation", ""))

            st.caption(
                "Sources: "
                + ", ".join(item.get("source_references", []))
            )

        # st.markdown("### Quantitative Evidence")

        # st.json(extraction.get("quantitative_evidence", []))




        st.markdown("### Quantitative Evidence")

        quantitative_evidence = extraction.get(
            "quantitative_evidence", []
        )

        if quantitative_evidence:

            for index, item in enumerate(
                quantitative_evidence, start=1
            ):

                with st.container(border=True):

                    st.markdown(
                        f"**{index}. {item.get('claim', 'Evidence')}**"
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        st.metric(
                            "Reported Figure",
                            item.get("figure", "Not specified")
                        )

                    with col2:
                        st.write("**Qualification and Context**")
                        st.write(
                            item.get("qualification", "")
                        )

                    st.caption(
                        "Sources: "
                        + ", ".join(
                            item.get("source_references", [])
                        )
                    )

        else:
            st.info("No quantitative evidence was extracted.")


        # st.markdown("### Recommendations")

        # st.json(extraction.get("recommendations", []))


        st.markdown("### Recommendations")

        recommendations = extraction.get("recommendations", [])

        if recommendations:

            for index, item in enumerate(recommendations, start=1):

                with st.container(border=True):

                    st.markdown(
                        f"**{index}. {item.get('recommendation', 'Recommendation')}**"
                    )

                    st.write(item.get("reason", ""))

                    st.caption(
                        "Sources: "
                        + ", ".join(item.get("source_references", []))
                    )

        else:
            st.info("No supported recommendations identified.")

        # st.markdown("### Research Gaps")

        # st.write(extraction.get("research_gaps", []))

        # st.markdown("### Evidence Limitations")

        # st.write(extraction.get("evidence_limitations", []))
        st.markdown("### Research Gaps")

        research_gaps = extraction.get("research_gaps", [])

        if research_gaps:

            for gap in research_gaps:
                st.markdown(f"- {gap}")

        else:
            st.info("No specific research gaps identified.")


        st.markdown("### Evidence Limitations")

        evidence_limitations = extraction.get(
            "evidence_limitations", []
        )

        if evidence_limitations:

            for limitation in evidence_limitations:
                st.markdown(f"- {limitation}")

        else:
            st.info("No specific evidence limitations identified.")

    # --------------------------------------------------
    # TAB 3: COMPARISON
    # --------------------------------------------------

    with tab3:

        st.subheader("Evidence Comparison")

        st.markdown("### Overall Assessment")

        st.info(
            comparison.get(
                "overall_assessment",
                "No overall assessment available."
            )
        )

        st.markdown("### Agreements Across Sources")

        if agreements:

            for item in agreements:

                with st.expander(
                    item.get("claim", "Common finding")
                ):

                    st.write(item.get("explanation", ""))

                    st.caption(
                        "Sources: "
                        + ", ".join(item.get("source_references", []))
                    )

        else:
            st.write("No supported agreements identified.")

        st.markdown("### Disagreements Across Sources")

        if disagreements:

            for item in disagreements:

                with st.expander(
                    item.get("issue", "Research disagreement")
                ):

                    for position in item.get("positions", []):

                        st.markdown(
                            f"**Position:** "
                            f"{position.get('position', '')}"
                        )

                        st.caption(
                            "Sources: "
                            + ", ".join(
                                position.get("source_references", [])
                            )
                        )

                    st.write(item.get("explanation", ""))

        else:
            st.write("No supported disagreements identified.")

        # st.markdown("### Evidence Strength Assessment")

        # st.json(comparison.get("evidence_assessment", []))

        st.markdown("### Evidence Strength Assessment")

        evidence_assessment = comparison.get(
            "evidence_assessment", []
        )

        if evidence_assessment:

            for index, item in enumerate(
                evidence_assessment, start=1
            ):

                with st.container(border=True):

                    st.markdown(
                        f"**{index}. {item.get('claim', 'Research Claim')}**"
                    )

                    st.markdown("**Evidence Assessment**")

                    st.write(item.get("assessment", ""))

                    st.markdown("**Evidence Limitations**")

                    st.write(item.get("limitations", ""))

                    st.caption(
                        "Sources: "
                        + ", ".join(
                            item.get("source_references", [])
                        )
                    )

        else:
            st.info("No evidence strength assessments available.")

        # st.markdown("### Source Comparison")

        # st.json(comparison.get("source_comparison", []))

        st.markdown("### Source Comparison")

        source_comparison = comparison.get(
            "source_comparison", []
        )

        if source_comparison:

            for item in source_comparison:

                source_id = item.get("source_id", "Unknown")

                with st.expander(f"Source {source_id}"):

                    st.markdown("**Contribution**")

                    st.write(item.get("contribution", ""))

                    st.markdown("**Limitations**")

                    st.write(item.get("limitations", ""))

        else:
            st.info("No source comparison available.")

        # st.markdown("### Unresolved Questions")

        # st.write(comparison.get("unresolved_questions", []))

        st.markdown("### Unresolved Questions")

        unresolved_questions = comparison.get(
            "unresolved_questions", []
        )

        if unresolved_questions:

            for index, question in enumerate(
                unresolved_questions, start=1
            ):

                st.markdown(f"{index}. {question}")

        else:
            st.info("No unresolved questions identified.")

    # --------------------------------------------------
    # TAB 4: FINAL REPORT
    # --------------------------------------------------

    with tab4:

        st.subheader("Final Research Report")

        st.markdown(report)

        st.divider()

        st.download_button(
            label="Download Research Report",
            data=report,
            file_name="autonomous_research_report.md",
            mime="text/markdown",
            type="primary",
            use_container_width=True
        )

    st.divider()

    st.caption(
        "Generated using the Autonomous Research Agent "
        "and Google Gemini."
    )

        # --------------------------------------------------
    # TAB 5: RESEARCH EVALUATION
    # --------------------------------------------------

    with tab5:

        st.subheader("Research Quality Evaluation")

        evaluation_result = data.get("evaluation")

        if not evaluation_result:
            st.info("No research evaluation is available.")

        elif not evaluation_result.get("success"):

            st.warning(
                "The research report was generated, "
                "but its quality evaluation failed."
            )

            st.caption(
                evaluation_result.get("error", "Unknown error")
            )

        else:

            evaluation = evaluation_result.get("evaluation", {})
            citation_audit = evaluation_result.get(
                "citation_audit", {}
            )

            # OVERALL SCORE

            overall_score = evaluation.get("overall_score", 0)

            st.markdown("### Overall Quality Score")

            st.metric(
                "Research Quality",
                f"{overall_score} / 5"
            )

            st.write(
                evaluation.get("evaluation_summary", "")
            )

            st.divider()

            # DIMENSION SCORES

            st.markdown("### Evaluation Dimensions")

            dimension_scores = evaluation.get(
                "dimension_scores", []
            )

            for start in range(0, len(dimension_scores), 2):

                columns = st.columns(2)

                for column, item in zip(
                    columns,
                    dimension_scores[start:start + 2]
                ):

                    with column:

                        dimension_name = item["dimension"].replace(
                            "_", " "
                        ).title()

                        score = item["score"]

                        st.metric(
                            dimension_name,
                            f"{score} / 5"
                        )

                        st.progress(score / 5)

                        st.caption(item["reason"])

            st.divider()

            # STRENGTHS AND WEAKNESSES

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### Strengths")

                for item in evaluation.get("strengths", []):
                    st.markdown(f"- {item}")

                if not evaluation.get("strengths"):
                    st.info("No strengths identified.")

            with col2:

                st.markdown("### Weaknesses")

                for item in evaluation.get("weaknesses", []):
                    st.markdown(f"- {item}")

                if not evaluation.get("weaknesses"):
                    st.info("No weaknesses identified.")

            st.divider()

            # CRITICAL ISSUES

            st.markdown("### Critical Issues")

            for item in evaluation.get("critical_issues", []):
                st.warning(item)

            if not evaluation.get("critical_issues"):
                st.success("No critical issues identified.")

            # IMPROVEMENT RECOMMENDATIONS

            st.markdown("### Improvement Recommendations")

            for index, item in enumerate(
                evaluation.get("improvement_recommendations", []),
                start=1
            ):
                st.markdown(f"{index}. {item}")

            # VERIFICATION NEEDED

            st.markdown("### Verification Needed")

            for item in evaluation.get("verification_needed", []):
                st.markdown(f"- {item}")

            # EVALUATION LIMITATIONS

            st.markdown("### Evaluation Limitations")

            for item in evaluation.get("evaluation_limitations", []):
                st.markdown(f"- {item}")

            st.divider()

            # CITATION AUDIT

            st.markdown("### Citation Audit")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Citations",
                citation_audit.get("citation_count", 0)
            )

            col2.metric(
                "Unique Sources Cited",
                citation_audit.get("unique_cited_sources", 0)
            )

            col3.metric(
                "Uncited Sources",
                len(citation_audit.get("uncited_sources", []))
            )

            invalid = citation_audit.get(
                "invalid_citations", []
            )

            if invalid:
                st.error(
                    f"Invalid source references: {', '.join(invalid)}"
                )
            else:
                st.success("No invalid source IDs detected.")

            if citation_audit.get("uncited_sources"):
                st.warning(
                    "Sources not cited in the report body: "
                    + ", ".join(citation_audit["uncited_sources"])
                )