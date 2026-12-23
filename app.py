import streamlit as st
import time
import html
import uuid
import threading
import concurrent.futures

# from src.multi_agent_research_assistant.pipeline.pipeline import research_pipeline
from src.multi_agent_research_assistant.pipeline.pipeline import research_pipeline


# =====================================================
# CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Research Crew",
    page_icon="🔎",
    layout="wide"
)

STEPS = [
    ("Search Agent", "Finds sources"),
    ("Reader Agent", "Reads and analyzes"),
    ("Writer Agent", "Drafts report"),
    ("Critic Agent", "Reviews report"),
]

ACTIVITIES = [
    ("🔎", "Search Agent", "Searching for relevant sources...", 0),
    ("🔎", "Search Agent", "Collecting and ranking results...", 0),
    ("📖", "Reader Agent", "Reading selected sources...", 1),
    ("📖", "Reader Agent", "Extracting important information...", 1),
    ("✍️", "Writer Agent", "Organizing research findings...", 2),
    ("✍️", "Writer Agent", "Drafting research report...", 2),
    ("🧐", "Critic Agent", "Reviewing report quality...", 3),
    ("🧐", "Critic Agent", "Checking clarity and completeness...", 3),
]

REQUIRED_KEYS = [
    "report",
    "feedback",
    "search_results",
    "scraped_results"
]


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&display=swap');

.stApp {
    background: radial-gradient(
        ellipse at 50% -10%,
        #3a1f4d 0%,
        #14121f 55%
    );
    color: #ece9f5;
}

.stApp, .stApp p, .stApp li,
.stApp h1, .stApp h2, .stApp h3,
.stApp input, .stApp button {
    font-family: 'Sora', sans-serif;
}

.stApp p, .stApp li,
.stApp h1, .stApp h2, .stApp h3 {
    color: #ece9f5;
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1 {
    font-size: 2.8rem !important;
    letter-spacing: -.04em;
    text-align: center;
}

.sub {
    text-align: center;
    opacity: .65;
    margin-bottom: 1.5rem;
}

.stTextInput div[data-baseweb="input"],
.stTextInput div[data-baseweb="base-input"] {
    background: #1e1b2e !important;
    border-radius: 999px;
}

.stTextInput input {
    color: #ff9fb2 !important;
    -webkit-text-fill-color: #ff9fb2 !important;
    caret-color: #ff6b8b;
    background: #1e1b2e !important;
    padding: .9rem 1.3rem;
}

.stTextInput input::placeholder {
    color: #8f89a8 !important;
    -webkit-text-fill-color: #8f89a8 !important;
}

.stFormSubmitButton button,
.stDownloadButton button {
    width: 100%;
    border: 0;
    border-radius: 999px;
    background: linear-gradient(
        90deg,
        #ff6b8b,
        #a46bff
    ) !important;
    min-height: 42px;
}

.stFormSubmitButton button p,
.stDownloadButton button p {
    color: white !important;
    font-weight: 600;
}

.agent-card {
    background: #211d31;
    border: 1px solid #403852;
    border-radius: 10px;
    padding: 10px;
    margin-bottom: 7px;
}

.agent-name {
    color: #ece9f5;
    font-size: 12px;
    font-weight: 600;
}

.agent-status {
    font-size: 11px;
    margin-top: 4px;
}

.terminal {
    background: #100e18;
    padding: 12px;
    border-radius: 10px;
    border: 1px solid #403852;
    font-family: monospace;
    min-height: 100px;
}

.terminal-title {
    color: #ff9fb2;
    font-size: 12px;
    font-weight: bold;
    margin-bottom: 12px;
}

.terminal-line {
    color: #8df5b2;
    font-size: 10px;
    margin-bottom: 7px;
    overflow-wrap: anywhere;
}

div[data-testid="stProgressBar"] > div {
    background: #322d48;
}

div[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(
        90deg,
        #ff6b8b,
        #a46bff
    );
}

.result-heading {
    color: #ece9f5;
    font-size: 23px;
    font-weight: 700;
    margin-top: 15px;
}

div[data-baseweb="tab-panel"] {
    background: white !important;
    border-radius: 12px;
    padding: 20px;
    color: #20202a !important;
}

div[data-baseweb="tab-panel"] p,
div[data-baseweb="tab-panel"] h1,
div[data-baseweb="tab-panel"] h2,
div[data-baseweb="tab-panel"] h3,
div[data-baseweb="tab-panel"] h4,
div[data-baseweb="tab-panel"] h5,
div[data-baseweb="tab-panel"] li,
div[data-baseweb="tab-panel"] span,
div[data-baseweb="tab-panel"] strong,
div[data-baseweb="tab-panel"] em,
div[data-baseweb="tab-panel"] blockquote {
    color: #20202a !important;
}

div[data-baseweb="tab-panel"] a {
    color: #7545c8 !important;
}

div[data-baseweb="tab-panel"] pre {
    background: #f1f1f5 !important;
    border: 1px solid #e2deea !important;
    border-radius: 8px;
    white-space: pre-wrap;
}

div[data-baseweb="tab-panel"] pre code,
div[data-baseweb="tab-panel"] code {
    background: #f1f1f5 !important;
    color: #292536 !important;
}

@media(max-width: 700px) {
    h1 {
        font-size: 2.1rem !important;
    }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# RESULT VALIDATION
# =====================================================

def validate_result(result):

    if not isinstance(result, dict):
        raise TypeError(
            "Pipeline must return a dictionary."
        )

    missing = [
        key for key in REQUIRED_KEYS
        if key not in result
    ]

    if missing:
        raise ValueError(
            f"Missing pipeline results: {missing}"
        )

    if not isinstance(result["report"], str):
        raise TypeError("Report must be a string.")

    if not result["report"].strip():
        raise ValueError("Generated report is empty.")

    if not isinstance(result["feedback"], str):
        raise TypeError("Feedback must be a string.")

    return result


# =====================================================
# GLOBAL RESEARCH JOB MANAGER
# =====================================================

class ResearchJobManager:

    def __init__(self):

        self.executor = concurrent.futures.ThreadPoolExecutor(
            max_workers=1,
            thread_name_prefix="research-worker"
        )

        self.lock = threading.Lock()
        self.job = None

    def submit(self, topic):

        with self.lock:

            if (
                self.job
                and self.job["status"] == "running"
            ):
                return None

            job_id = str(uuid.uuid4())

            future = self.executor.submit(
                research_pipeline,
                topic
            )

            self.job = {
                "id": job_id,
                "topic": topic,
                "future": future,
                "status": "running",
                "result": None,
                "error": None,
                "started_at": time.time(),
                "completed_at": None
            }

            return job_id

    def get_job(self):

        with self.lock:

            if not self.job:
                return None

            job = self.job

            if (
                job["status"] == "running"
                and job["future"].done()
            ):

                try:
                    result = validate_result(
                        job["future"].result()
                    )

                    job["result"] = result
                    job["status"] = "completed"

                except Exception as error:

                    job["error"] = str(error)
                    job["status"] = "failed"

                job["completed_at"] = time.time()

            return {
                "id": job["id"],
                "topic": job["topic"],
                "status": job["status"],
                "result": job["result"],
                "error": job["error"],
                "started_at": job["started_at"],
                "completed_at": job["completed_at"]
            }


@st.cache_resource
def get_job_manager():
    return ResearchJobManager()


manager = get_job_manager()