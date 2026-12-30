import streamlit as st
from workflow import run_and_export_report


st.set_page_config(
    page_title="AI Research Report Generator",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Research Report Generator")

st.write(
    "Generate professional research reports using "
    "AI-powered research, summarization, and writing agents."
)

topic = st.text_input(
    "Enter your research topic",
    placeholder="Example: Applications of AI in Healthcare"
)

if st.button("Generate Report", type="primary"):

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:
        with st.spinner("Researching and generating your report..."):

            try:
                result = run_and_export_report(topic)

                st.session_state["report"] = result["report"]
                st.session_state["pdf_path"] = result["pdf_path"]
                st.session_state["docx_path"] = result["docx_path"]

                st.success("Your research report is ready!")

            except Exception as error:
                st.error(f"Report generation failed: {error}")


if "report" in st.session_state:

    st.subheader("Generated Research Report")

    st.markdown(st.session_state["report"])

    st.subheader("Download Your Report")

    with open(st.session_state["pdf_path"], "rb") as pdf_file:
        st.download_button(
            label="Download PDF",
            data=pdf_file,
            file_name="research_report.pdf",
            mime="application/pdf"
        )

    with open(st.session_state["docx_path"], "rb") as docx_file:
        st.download_button(
            label="Download Word Document",
            data=docx_file,
            file_name="research_report.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )