import streamlit as st
import tempfile
import os
from fpdf import FPDF
from profiler import profile_dataset
from insights import get_ai_insights
from charts import plot_nulls, plot_distributions, plot_correlation

st.set_page_config(page_title="AI EDA Assistant", layout="wide")
st.title("🧠 AI-Powered EDA Assistant")
st.caption("Upload any CSV or Excel file — get instant AI-generated insights")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "last_insights" not in st.session_state:
    st.session_state.last_insights = ""

def generate_pdf(text):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "AI-Generated EDA Insights", ln=True)
    pdf.ln(3)

    # Clean all special characters
    clean_text = (
        text
        .replace("\u2022", "-")
        .replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2013", "-")
        .replace("\u2014", "-")
        .replace("\u2192", "->")
        .replace("\u2190", "<-")
        .replace("\u00b0", " degrees")
        .replace("\u00e9", "e")
        .replace("**", "")
        .replace("##", "")
        .replace("*", "-")
        .replace("#", "")
        .encode("ascii", "ignore")
        .decode("ascii")
    )

    pdf.set_font("Helvetica", size=10)

    # Get usable page width
    page_width = pdf.w - 2 * pdf.l_margin

    for line in clean_text.split("\n"):
        line = line.strip()
        if line == "":
            pdf.ln(4)
        else:
            # Split long lines into chunks that fit the page
            words = line.split(" ")
            current_line = ""
            for word in words:
                test_line = current_line + " " + word if current_line else word
                if pdf.get_string_width(test_line) <= page_width:
                    current_line = test_line
                else:
                    if current_line:
                        pdf.cell(0, 6, current_line, ln=True)
                    current_line = word
            if current_line:
                pdf.cell(0, 6, current_line, ln=True)
        
    return bytes(pdf.output())

uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file",
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:
    suffix = ".csv" if uploaded_file.name.endswith(".csv") else ".xlsx"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getbuffer())
        tmp_path = tmp.name

    try:
        df, summary = profile_dataset(tmp_path)
        st.success(f"✅ Loaded **{summary['shape'][0]:,} rows** × **{summary['shape'][1]} columns**")

        with st.expander("📋 Preview Raw Data"):
            st.dataframe(df.head(20), use_container_width=True)

        st.subheader("📊 Visual Profile")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Missing Values**")
            st.pyplot(plot_nulls(df))
            st.markdown("**Distributions**")
            st.pyplot(plot_distributions(df))
        with col2:
            st.markdown("**Correlation Matrix**")
            st.pyplot(plot_correlation(df))

        st.subheader("🤖 AI-Generated Insights")
        if st.button("✨ Generate Insights"):
            with st.spinner("Analysing your data..."):
                try:
                    insights = get_ai_insights(summary)
                    st.session_state.last_insights = insights
                    st.markdown(insights)
                except Exception as e:
                    st.error(f"API error: {e}")

        if st.session_state.last_insights:
            st.markdown(st.session_state.last_insights)
            col_a, col_b = st.columns(2)
            with col_a:
                st.download_button(
                    label="📄 Download as TXT",
                    data=st.session_state.last_insights,
                    file_name="ai_insights.txt",
                    mime="text/plain"
                )
            with col_b:
                try:
                    pdf_data = generate_pdf(st.session_state.last_insights)
                    st.download_button(
                        label="📑 Download as PDF",
                        data=pdf_data,
                        file_name="ai_insights.pdf",
                        mime="application/pdf"
                    )
                except Exception as e:
                    st.error(f"PDF error: {e}")

        st.subheader("💬 Ask Questions About Your Data")
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.chat_message("user").markdown(msg["content"])
            else:
                st.chat_message("assistant").markdown(msg["content"])

        user_q = st.chat_input("e.g. Which region has the highest sales?")
        if user_q:
            st.session_state.chat_history.append({"role": "user", "content": user_q})
            st.chat_message("user").markdown(user_q)
            with st.spinner("Thinking..."):
                try:
                    answer = get_ai_insights(
                        summary,
                        user_question=user_q,
                        chat_history=st.session_state.chat_history
                    )
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                    st.chat_message("assistant").markdown(answer)
                except Exception as e:
                    st.error(f"API error: {e}")

        if st.button("🗑️ Clear Chat History"):
            st.session_state.chat_history = []
            st.rerun()

    except Exception as e:
        st.error(f"Could not read file: {e}")
    finally:
        os.unlink(tmp_path)

else:
    st.info("👆 Upload a CSV or Excel file above to get started.")