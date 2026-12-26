
import streamlit as st
import json

from database.db import (
    initialize_db,
    get_all_analyses,
    delete_analysis,
    delete_all_analyses
)

from utils.report_generator import generate_pdf_report

initialize_db()

# Page heading
st.title("📊 Analysis History")

st.markdown(
    "Review your previous resume analyses, download reports, "
    "and manage your saved records."
)

st.divider()

# Retrieve analysis records
analyses = get_all_analyses()

st.header("📁 Your Previous Analyses")

if not analyses:

    st.info(
        "No analysis history is available yet. "
        "Analyze a resume to see your results here."
    )

else:

    # Calculate statistics
    total_analyses = len(analyses)

    scores = [
        float(record[3])
        for record in analyses
        if record[3] is not None
    ]

    average_score = sum(scores) / len(scores) if scores else 0
    highest_score = max(scores) if scores else 0
    lowest_score = min(scores) if scores else 0

    st.success(f"{total_analyses} analysis record(s) found.")

    # Statistics dashboard
    st.subheader("📈 Analysis Statistics")

    stat1, stat2, stat3, stat4 = st.columns(4)

    with stat1:
        st.metric("Total Analyses", total_analyses)

    with stat2:
        st.metric("Average Coverage", f"{average_score:.1f}%")

    with stat3:
        st.metric("Highest Coverage", f"{highest_score:.1f}%")

    with stat4:
        st.metric("Lowest Coverage", f"{lowest_score:.1f}%")

    st.divider()

    # Delete all records
    st.subheader("🗑️ Manage Analysis History")

    if st.button("Delete All Analysis Records", type="secondary"):
        st.session_state.confirm_delete_all = True

    if st.session_state.get("confirm_delete_all", False):

        st.warning(
            "Are you sure you want to delete ALL analysis records? "
            "This action cannot be undone."
        )

        confirm_col, cancel_col = st.columns(2)

        with confirm_col:
            if st.button("Yes, Delete All", type="primary"):
                deleted_count = delete_all_analyses()

                st.session_state.confirm_delete_all = False

                st.success(
                    f"{deleted_count} analysis record(s) deleted."
                )

                st.rerun()

        with cancel_col:
            if st.button("Cancel"):
                st.session_state.confirm_delete_all = False
                st.rerun()

    st.divider()

    # Individual analysis records
    st.subheader("📄 Saved Analysis Records")

    for record in analyses:

        (
            analysis_id,
            resume_filename,
            job_description,
            keyword_coverage,
            matched_skills,
            missing_skills,
            additional_skills,
            section_results,
            suggestions,
            created_at
        ) = record

        # Convert stored JSON into Python objects
        matched_skills = json.loads(matched_skills)
        missing_skills = json.loads(missing_skills)
        additional_skills = json.loads(additional_skills)
        section_results = json.loads(section_results)
        suggestions = json.loads(suggestions)

        with st.expander(
            f"📄 {resume_filename} | Analysis ID: {analysis_id}"
        ):

            st.caption(f"Analysis Date: {created_at}")

            st.metric(
                "Job Description Keyword Coverage",
                f"{keyword_coverage}%"
            )

            st.progress(float(keyword_coverage) / 100)

            st.divider()

            # Skill comparison
            st.subheader("🎯 Skill Comparison")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown("**✅ Matched Skills**")

                if matched_skills:
                    for skill in matched_skills:
                        st.success(skill)
                else:
                    st.info("No matched skills.")

            with col2:
                st.markdown("**❌ Missing Skills**")

                if missing_skills:
                    for skill in missing_skills:
                        st.error(skill)
                else:
                    st.success("No missing skills!")

            with col3:
                st.markdown("**➕ Additional Skills**")

                if additional_skills:
                    for skill in additional_skills:
                        st.info(skill)
                else:
                    st.info("No additional skills.")

            st.divider()

            # Resume section analysis
            st.subheader("📝 Resume Section Analysis")

            present_col, missing_col = st.columns(2)

            with present_col:
                st.markdown("**✅ Present Sections**")

                for section, found in section_results.items():
                    if found:
                        st.success(section)

            with missing_col:
                st.markdown("**⚠️ Missing Sections**")

                for section, found in section_results.items():
                    if not found:
                        st.warning(section)

            st.divider()

            # Improvement suggestions
            st.subheader("💡 Improvement Suggestions")

            if suggestions:
                for index, suggestion in enumerate(
                    suggestions,
                    start=1
                ):
                    st.info(f"{index}. {suggestion}")
            else:
                st.info("No suggestions available.")

            st.divider()

            # PDF download
            st.subheader("📥 Download Report")

            pdf_report = generate_pdf_report(
                resume_filename=resume_filename,
                job_description=job_description,
                keyword_coverage=keyword_coverage,
                matched_skills=matched_skills,
                missing_skills=missing_skills,
                additional_skills=additional_skills,
                section_results=section_results,
                suggestions=suggestions
            )

            st.download_button(
                label="Download This Analysis (PDF)",
                data=pdf_report,
                file_name=f"resume_analysis_{analysis_id}.pdf",
                mime="application/pdf",
                key=f"download_{analysis_id}",
                use_container_width=True
            )

            st.divider()

            # Individual record deletion
            if st.button(
                "🗑️ Delete This Analysis",
                key=f"delete_{analysis_id}"
            ):
                st.session_state[
                    f"confirm_delete_{analysis_id}"
                ] = True

            if st.session_state.get(
                f"confirm_delete_{analysis_id}",
                False
            ):

                st.warning(
                    "Are you sure you want to delete this analysis?"
                )

                yes_col, no_col = st.columns(2)

                with yes_col:
                    if st.button(
                        "Confirm Delete",
                        key=f"confirm_{analysis_id}",
                        type="primary"
                    ):

                        deleted = delete_analysis(analysis_id)

                        st.session_state[
                            f"confirm_delete_{analysis_id}"
                        ] = False

                        if deleted:
                            st.success("Analysis deleted successfully!")
                        else:
                            st.error("Analysis record was not found.")

                        st.rerun()

                with no_col:
                    if st.button(
                        "Cancel",
                        key=f"cancel_{analysis_id}"
                    ):

                        st.session_state[
                            f"confirm_delete_{analysis_id}"
                        ] = False

                        st.rerun()

            # View original job description
            with st.expander("View Job Description"):
                st.write(job_description)

st.divider()

st.caption(
    "AI Resume Analyzer | Analysis History"
)
