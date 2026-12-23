
# import streamlit as st
# import time
# import html
# import concurrent.futures

# # from multi_agent_research_assistant.pipeline.pipeline import research_pipeline
# from src.multi_agent_research_assistant.pipeline.pipeline import research_pipeline


# # =====================================================
# # CONFIGURATION
# # =====================================================

# STEPS = [
#     ("Search Agent", "Finds sources"),
#     ("Reader Agent", "Reads and analyzes"),
#     ("Writer Agent", "Drafts report"),
#     ("Critic Agent", "Reviews report"),
# ]

# st.set_page_config(
#     page_title="Research Crew",
#     page_icon="🔎",
#     layout="wide",
# )


# # =====================================================
# # CUSTOM CSS
# # =====================================================

# st.markdown("""
# <style>

# @import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&display=swap');

# .stApp {
#     background: radial-gradient(
#         ellipse at 50% -10%,
#         #3a1f4d 0%,
#         #14121f 55%
#     );
#     color: #ece9f5;
# }

# .stApp, .stApp p, .stApp li,
# .stApp h1, .stApp h2, .stApp h3,
# .stApp input, .stApp button {
#     font-family: 'Sora', sans-serif;
# }

# .stApp p, .stApp li,
# .stApp h1, .stApp h2, .stApp h3 {
#     color: #ece9f5;
# }

# header[data-testid="stHeader"] {
#     background: transparent;
# }

# h1 {
#     font-size: 2.8rem !important;
#     letter-spacing: -.04em;
#     text-align: center;
# }

# .sub {
#     text-align: center;
#     opacity: .65;
#     margin-bottom: 1.5rem;
# }

# /* INPUT */

# .stTextInput div[data-baseweb="input"],
# .stTextInput div[data-baseweb="base-input"] {
#     background: #1e1b2e !important;
#     border-radius: 999px;
# }

# .stTextInput input {
#     color: #ff9fb2 !important;
#     -webkit-text-fill-color: #ff9fb2 !important;
#     caret-color: #ff6b8b;
#     background: #1e1b2e !important;
#     padding: .9rem 1.3rem;
# }

# .stTextInput input::placeholder {
#     color: #8f89a8 !important;
#     -webkit-text-fill-color: #8f89a8 !important;
# }

# /* BUTTONS */

# .stFormSubmitButton button,
# .stDownloadButton button {
#     width: 100%;
#     border: 0;
#     border-radius: 999px;
#     background: linear-gradient(
#         90deg,
#         #ff6b8b,
#         #a46bff
#     ) !important;
#     min-height: 42px;
# }

# .stFormSubmitButton button p,
# .stDownloadButton button p {
#     color: white !important;
#     font-weight: 600;
# }

# /* COMPACT AGENT CARDS */

# .agent-card {
#     background: #211d31;
#     border: 1px solid #403852;
#     border-radius: 10px;
#     padding: 10px;
#     margin-bottom: 7px;
# }

# .agent-name {
#     color: #ece9f5;
#     font-size: 12px;
#     font-weight: 600;
# }

# .agent-status {
#     font-size: 11px;
#     margin-top: 4px;
# }

# /* TERMINAL */

# .terminal {
#     background: #100e18;
#     padding: 12px;
#     border-radius: 10px;
#     border: 1px solid #403852;
#     font-family: monospace;
#     min-height: 100px;
# }

# .terminal-title {
#     color: #ff9fb2;
#     font-size: 12px;
#     font-weight: bold;
#     margin-bottom: 12px;
# }

# .terminal-line {
#     color: #8df5b2;
#     font-size: 10px;
#     margin-bottom: 7px;
#     overflow-wrap: anywhere;
# }

# /* PROGRESS */

# div[data-testid="stProgressBar"] > div {
#     background: #322d48;
# }

# div[data-testid="stProgressBar"] > div > div {
#     background: linear-gradient(
#         90deg,
#         #ff6b8b,
#         #a46bff
#     );
# }

# /* RESULTS AREA */

# .result-heading {
#     color: #ece9f5;
#     font-size: 23px;
#     font-weight: 700;
#     margin-top: 15px;
# }

# /* WHITE OUTPUT PANELS */

# div[data-baseweb="tab-panel"] {
#     background: #ffffff !important;
#     border-radius: 12px;
#     padding: 20px;
#     color: #20202a !important;
# }

# div[data-baseweb="tab-panel"] p,
# div[data-baseweb="tab-panel"] h1,
# div[data-baseweb="tab-panel"] h2,
# div[data-baseweb="tab-panel"] h3,
# div[data-baseweb="tab-panel"] h4,
# div[data-baseweb="tab-panel"] h5,
# div[data-baseweb="tab-panel"] li,
# div[data-baseweb="tab-panel"] span,
# div[data-baseweb="tab-panel"] strong,
# div[data-baseweb="tab-panel"] em,
# div[data-baseweb="tab-panel"] blockquote {
#     color: #20202a !important;
# }

# div[data-baseweb="tab-panel"] a {
#     color: #7545c8 !important;
# }

# div[data-baseweb="tab-panel"] pre {
#     background: #f1f1f5 !important;
#     border: 1px solid #e2deea !important;
#     border-radius: 8px;
#     white-space: pre-wrap;
# }

# div[data-baseweb="tab-panel"] pre code,
# div[data-baseweb="tab-panel"] code {
#     background: #f1f1f5 !important;
#     color: #292536 !important;
# }

# div[data-baseweb="tab-panel"] table {
#     color: #20202a !important;
# }

# div[data-baseweb="tab-panel"] th {
#     background: #eeeaf5 !important;
#     color: #20202a !important;
# }

# div[data-baseweb="tab-panel"] td {
#     color: #20202a !important;
# }

# div[data-baseweb="tab-panel"] .stDownloadButton button p {
#     color: white !important;
# }

# /* ALERTS */

# div[data-testid="stAlert"] {
#     background: #ffe3e8 !important;
# }

# div[data-testid="stAlert"] p,
# div[data-testid="stAlert"] span {
#     color: #20202a !important;
# }

# /* MOBILE */

# @media(max-width: 700px) {
#     h1 {
#         font-size: 2.1rem !important;
#     }
# }

# </style>
# """, unsafe_allow_html=True)


# # =====================================================
# # SESSION STATE
# # =====================================================

# if "result" not in st.session_state:
#     st.session_state.result = None

# if "topic" not in st.session_state:
#     st.session_state.topic = ""


# # =====================================================
# # HEADER
# # =====================================================

# st.title("🔎 Research Crew")

# st.markdown(
#     '<p class="sub">One topic in. A reviewed report out.</p>',
#     unsafe_allow_html=True
# )


# # =====================================================
# # DASHBOARD LAYOUT
# # LEFT = SEARCH + RESULTS
# # RIGHT = LIVE ACTIVITY
# # =====================================================

# left_col, right_col = st.columns(
#     [2.2, 1],
#     gap="large"
# )


# # =====================================================
# # LEFT SIDE: SEARCH
# # =====================================================

# with left_col:

#     st.markdown("### 🔍 Research Workspace")

#     with st.form("research_form"):

#         topic = st.text_input(
#             "Research Topic",
#             placeholder="What should we research?",
#             label_visibility="collapsed",
#         )

#         run = st.form_submit_button(
#             "🚀 Start Research",
#             use_container_width=True
#         )

#     st.markdown(
#         '<div class="result-heading">📚 Research Results</div>',
#         unsafe_allow_html=True
#     )

#     # Results will appear here, directly below search.

#     results_placeholder = st.empty()


# # =====================================================
# # RIGHT SIDE: COMPACT LIVE MONITOR
# # =====================================================

# with right_col:

#     st.markdown("### ⚡ Live Monitor")

#     live_status = st.empty()

#     live_timer = st.empty()

#     live_progress = st.progress(
#         100 if st.session_state.result else 0
#     )

#     st.markdown("#### 🤖 AI Agents")

#     agent_placeholder = st.empty()

#     st.markdown("#### 💻 Terminal")

#     activity_placeholder = st.empty()


# # =====================================================
# # RENDER AGENT CARDS
# # =====================================================

# def render_agents(active_index=None, completed=False):

#     cards = []

#     for i, (agent, desc) in enumerate(STEPS):

#         if completed or (
#             active_index is not None and i < active_index
#         ):
#             status = "✅ Completed"
#             color = "#38c98b"

#         elif active_index == i:
#             status = "⚡ Working..."
#             color = "#ff6b8b"

#         else:
#             status = "⏳ Waiting"
#             color = "#999999"

#         cards.append(
#             f'<div class="agent-card">'
#             f'<div class="agent-name">'
#             f'{html.escape(agent)}</div>'
#             f'<div class="agent-status" style="color:{color}">'
#             f'{status}</div>'
#             f'</div>'
#         )

#     agent_placeholder.markdown(
#         ''.join(cards),
#         unsafe_allow_html=True
#     )


# # =====================================================
# # RENDER TERMINAL
# # =====================================================

# def render_logs(logs):

#     lines = [
#         '<div class="terminal">',
#         '<div class="terminal-title">● RESEARCH TERMINAL</div>'
#     ]

#     for log in logs[-7:]:

#         lines.append(
#             f'<div class="terminal-line">'
#             f'› {html.escape(log)}'
#             f'</div>'
#         )

#     lines.append('</div>')

#     activity_placeholder.markdown(
#         ''.join(lines),
#         unsafe_allow_html=True
#     )


# # =====================================================
# # RESEARCH EXECUTION
# # =====================================================

# def run_research(topic):

#     start_time = time.time()

#     logs = []

#     activities = [
#         ("🔎", "Search Agent", "Searching for relevant sources...", 0),
#         ("🔎", "Search Agent", "Collecting and ranking results...", 0),
#         ("📖", "Reader Agent", "Reading selected sources...", 1),
#         ("📖", "Reader Agent", "Extracting important information...", 1),
#         ("✍️", "Writer Agent", "Organizing research findings...", 2),
#         ("✍️", "Writer Agent", "Drafting research report...", 2),
#         ("🧐", "Critic Agent", "Reviewing report quality...", 3),
#         ("🧐", "Critic Agent", "Checking clarity and completeness...", 3),
#     ]

#     live_status.markdown("⏳ Initializing research agents...")

#     render_agents(0)

#     # Run the pipeline in the background.

#     with concurrent.futures.ThreadPoolExecutor(
#         max_workers=1
#     ) as executor:

#         future = executor.submit(
#             research_pipeline,
#             topic
#         )

#         activity_index = 0

#         while not future.done():

#             elapsed = int(time.time() - start_time)

#             emoji, agent, message, agent_index = activities[
#                 activity_index % len(activities)
#             ]

#             # LIVE STATUS

#             live_status.markdown(
#                 f"**{emoji} {message}**"
#             )

#             live_timer.caption(
#                 f"⏱️ Elapsed: {elapsed} seconds"
#             )

#             # AGENT STATUS

#             render_agents(agent_index)

#             # TERMINAL

#             logs.append(
#                 f"[{elapsed}s] {agent}: {message}"
#             )

#             render_logs(logs)

#             # SIMULATED PROGRESS

#             progress = min(
#                 95,
#                 int((activity_index + 1) / 8 * 90)
#             )

#             live_progress.progress(progress)

#             time.sleep(1)

#             activity_index += 1

#         result = future.result()

#     # VALIDATE PIPELINE RESULT

#     if not isinstance(result, dict):

#         raise TypeError(
#             "Pipeline must return a dictionary."
#         )

#     required_keys = [
#         "report",
#         "feedback",
#         "search_results",
#         "scraped_results"
#     ]

#     missing = [
#         key for key in required_keys
#         if key not in result
#     ]

#     if missing:

#         raise ValueError(
#             f"Missing pipeline results: {missing}"
#         )

#     if not result["report"]:

#         raise ValueError(
#             "Generated report is empty."
#         )

#     # COMPLETION

#     live_progress.progress(100)

#     live_status.success(
#         "🎉 Research completed!"
#     )

#     live_timer.caption(
#         f"⏱️ Total time: {int(time.time() - start_time)} seconds"
#     )

#     render_agents(completed=True)

#     logs.append("Research completed successfully.")

#     render_logs(logs)

#     return result


# # =====================================================
# # RENDER RESULTS
# # =====================================================

# def render_results(result):

#     with results_placeholder.container():

#         st.markdown("---")

#         st.markdown("## 📄 Generated Research Report")

#         st.caption(
#             "Your reviewed research is ready."
#         )

#         report_tab, critique_tab, sources_tab = st.tabs([
#             "📄 Report",
#             "🧐 Critique",
#             "🔬 Raw Research"
#         ])

#         # REPORT

#         with report_tab:

#             st.markdown(result["report"])

#             st.divider()

#             st.download_button(
#                 label="⬇️ Download Research Report",
#                 data=result["report"],
#                 file_name="research_report.md",
#                 mime="text/markdown",
#                 use_container_width=True
#             )

#         # CRITIQUE

#         with critique_tab:

#             st.markdown(result["feedback"])

#         # SOURCES

#         with sources_tab:

#             st.markdown("### 🔎 Search Results")

#             st.write(result["search_results"])

#             st.divider()

#             st.markdown("### 📖 Scraped Content")

#             st.write(result["scraped_results"])


# # =====================================================
# # INITIAL DASHBOARD STATE
# # =====================================================

# if st.session_state.result:

#     render_agents(completed=True)

#     live_status.success("🎉 Research completed!")

#     render_results(st.session_state.result)

# else:

#     render_agents()

#     live_status.info(
#         "Waiting for a research topic..."
#     )

#     live_timer.caption(
#         "⏱️ Elapsed: 0 seconds"
#     )

#     render_logs([
#         "Research Crew initialized.",
#         "Waiting for your research request..."
#     ])


# # =====================================================
# # START RESEARCH
# # =====================================================

# if run:

#     if not topic.strip():

#         st.warning(
#             "Please enter a research topic."
#         )

#     else:

#         st.session_state.result = None
#         st.session_state.topic = topic.strip()

#         # Clear old results.

#         results_placeholder.empty()

#         try:

#             result = run_research(
#                 topic.strip()
#             )

#             st.session_state.result = result

#             # Show report in the LEFT workspace.

#             render_results(result)

#             # Keep the celebration!

#             st.balloons()

#             st.success(
#                 "🎉 Your research report is ready!"
#             )

#         except Exception as e:

#             live_status.error(
#                 "Research failed."
#             )

#             st.error(
#                 f"Research failed: {e}"
#             )

#             st.exception(e)

import sys
import subprocess

print("Python executable:", sys.executable)

subprocess.run([
    sys.executable,
    "-m",
    "pip",
    "show",
    "langchain-community"
])