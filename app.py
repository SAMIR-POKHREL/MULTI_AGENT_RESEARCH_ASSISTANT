
import streamlit as st
from src.multi_agent_research_assistant.pipeline.pipeline import research_pipeline

# Page configuration
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
    .main-title {
        font-size: 36px;
        font-weight: 700;
        color: #4F8BF9;
    }
    .subtitle {
        color: gray;
        font-size: 16px;
    }
    div.stButton > button {
        width: 100%;
        border-radius: 8px;
        height: 45px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="main-title">🔬 AI Research Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Multi-agent research powered by AI</div>',
    unsafe_allow_html=True
)

st.divider()


# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    st.info(
        "Your research is performed using four stages:"
    )

    st.markdown("""
    1. 🔎 Search Agent
    2. 📖 Reader Agent
    3. ✍️ Writer Agent
    4. 🧐 Critic Agent
    """)

    st.divider()
    st.caption("AI Research Assistant v1.0")


# Main input
st.subheader("What would you like to research?")

topic = st.text_area(
    "Enter your research topic",
    placeholder="e.g. Impact of AI on software engineering...",
    height=100
)

run_button = st.button(
    "🚀 Start Research",
    type="primary"
)


# Run pipeline
if run_button:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:
        try:
            with st.spinner("Initializing research agents..."):
                st.markdown("Research may take some minutes......")
                # Run research pipeline
                result = research_pipeline(topic.strip())

            st.success("Research completed successfully!")

            st.divider()

            # Research pipeline status
            st.subheader("📊 Research Pipeline")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.success("✓ Search Agent")

            with col2:
                st.success("✓ Reader Agent")

            with col3:
                st.success("✓ Writer Agent")

            with col4:
                st.success("✓ Critic Agent")

            st.divider()

            # Search results
            with st.expander("🔎 Search Results", expanded=False):
                st.markdown(result["search_results"])

            # Scraped content
            with st.expander("📖 Scraped Content", expanded=False):
                st.markdown(result["scraped_results"])

            # Final report
            st.subheader("📄 Final Research Report")

            report = result["report"]

            st.markdown(report)

            st.download_button(
                label="⬇️ Download Research Report",
                data=str(report),
                file_name="research_report.md",
                mime="text/markdown",
                type="primary"
            )

            st.divider()

            # Critic feedback
            st.subheader("🧐 Critic Feedback")

            st.markdown(result["feedback"])

        except Exception as e:
            st.error(f"Research failed: {str(e)}")
            st.exception(e)
