
import streamlit as st
import pandas as pd
import plotly.express as px
import requests
import hashlib

API_URL = "http://127.0.0.1:8000"


def get_backend_dataset_info():
    try:
        response = requests.get(
            f"{API_URL}/dataset",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException:
        return None

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="NEXUS AI | Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #080B14;
    color: #F8FAFC;
}

/* Header */
header[data-testid="stHeader"] {
    background: rgba(8, 11, 20, 0);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0D1220;
    border-right: 1px solid rgba(139, 92, 246, 0.15);
}

/* Main container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Brand */
.brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
    background: linear-gradient(90deg, #A78BFA, #22D3EE);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand-caption {
    color: #64748B;
    font-size: 11px;
    letter-spacing: 3px;
    margin-top: -5px;
}

/* Hero */
.hero-title {
    font-size: 42px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #F8FAFC;
    margin-bottom: 5px;
}

.hero-gradient {
    background: linear-gradient(90deg, #A78BFA, #22D3EE);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: #94A3B8;
    font-size: 15px;
    margin-bottom: 30px;
}

/* Status */
.status-pill {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 30px;
    background: rgba(16, 185, 129, 0.10);
    border: 1px solid rgba(16, 185, 129, 0.25);
    color: #34D399;
    font-size: 12px;
    font-weight: 600;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(
        145deg,
        rgba(30, 41, 59, 0.75),
        rgba(15, 23, 42, 0.85)
    );
    border: 1px solid rgba(148, 163, 184, 0.13);
    border-radius: 16px;
    padding: 22px;
    min-height: 125px;
}

.metric-label {
    color: #94A3B8;
    font-size: 13px;
}

.metric-value {
    color: #F8FAFC;
    font-size: 28px;
    font-weight: 750;
    margin-top: 12px;
}

/* Section headings */
.section-title {
    font-size: 19px;
    font-weight: 700;
    color: #F1F5F9;
    margin-bottom: 5px;
}

.section-caption {
    color: #64748B;
    font-size: 12px;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    border: 1px solid rgba(139, 92, 246, 0.4);
    background: linear-gradient(90deg, #7C3AED, #6D5AE6);
    color: white;
    font-weight: 600;
    min-height: 42px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #A78BFA;
    box-shadow: 0 0 18px rgba(139, 92, 246, 0.25);
}

/* Inputs */
.stTextInput input,
.stTextArea textarea {
    background: #111827;
    color: #F8FAFC;
    border: 1px solid #293449;
    border-radius: 10px;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: rgba(30, 41, 59, 0.35);
    border: 1px dashed rgba(139, 92, 246, 0.55);
    border-radius: 16px;
    padding: 15px;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: rgba(148, 163, 184, 0.12);
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">✦ NEXUS AI</div>
    <div class="brand-caption">INTELLIGENCE WORKSPACE</div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### WORKSPACE")

    st.button("◈  Overview", use_container_width=True)
    st.button("▤  Data Explorer", use_container_width=True)
    st.button("✧  AI Analyst", use_container_width=True)
    st.button("◷  History", use_container_width=True)

    st.divider()

    st.markdown("### SYSTEM")

    st.markdown(
        '<span class="status-pill">● AI ENGINE READY</span>',
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.caption("NEXUS AI  •  VERSION 1.0.0")


# ==================================================
# MAIN HERO SECTION
# ==================================================

st.markdown(
    '<span class="status-pill">● WORKSPACE ACTIVE</span>',
    unsafe_allow_html=True
)

st.markdown(
    """
<div style="margin-top:22px;">
    <div class="hero-title">
        Your data.<br>
        <span class="hero-gradient">
            Infinite intelligence.
        </span>
    </div>
    <div class="hero-subtitle">
        Transform raw datasets into meaningful insights
        with your AI-powered data analyst.
    </div>
</div>
""",
    unsafe_allow_html=True
)


# ==================================================
# DATASET UPLOAD
# ==================================================

st.markdown(
    """
    <div class="section-title">Your data workspace</div>
    <div class="section-caption">
        Import your data and let NEXUS AI uncover its potential.
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx"],
    help="Supported formats: CSV and Excel (.xlsx)",
    key="dataset_uploader"
)

if uploaded_file is not None:

    try:
        # Read uploaded file locally for Streamlit analytics
        file_bytes = uploaded_file.getvalue()

        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        else:
            df = pd.read_excel(uploaded_file)

        st.session_state["dataset"] = df
        st.session_state["dataset_name"] = uploaded_file.name

        # Generate a unique fingerprint for this file
        file_fingerprint = hashlib.sha256(file_bytes).hexdigest()

        # Check the dataset currently active in the backend
        backend_info = get_backend_dataset_info()

        # Upload when the file changes or the backend has no active dataset
        if (
            st.session_state.get("backend_uploaded_file") != file_fingerprint
            or backend_info is None
            or backend_info.get("filename") != uploaded_file.name
        ):

            with st.spinner("Uploading dataset to NEXUS AI backend..."):

                response = requests.post(
                    "http://127.0.0.1:8000/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            file_bytes,
                            uploaded_file.type or "application/octet-stream"
                        )
                    },
                    timeout=120
                )

                response.raise_for_status()

                upload_result = response.json()

                st.session_state["backend_uploaded_file"] = file_fingerprint

            st.success(
                f"Dataset connected to AI backend: {upload_result['filename']}"
            )

        else:
            st.success("Dataset is already connected to the AI backend.")

    except requests.exceptions.RequestException as e:

        st.error(f"Unable to connect dataset to AI backend: {e}")

    except Exception as e:

        st.error(f"Unable to process dataset: {e}")


# Retrieve uploaded dataset and active backend dataset information
dataset = st.session_state.get("dataset")
backend_dataset_info = get_backend_dataset_info()


# ==================================================
# WORKSPACE METRICS
# ==================================================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("### WORKSPACE OVERVIEW")

metrics = [
    (
        "DATASETS",
        "1" if backend_dataset_info else "Offline"
    ),
    (
        "TOTAL RECORDS",
        f"{backend_dataset_info['rows']:,}"
        if backend_dataset_info else "—"
    ),
    ("AI ENGINE", "Gemini"),
    ("ANALYSIS MODE", "AI + SQL")
]

metric_columns = st.columns(4)

for col, (label, value) in zip(metric_columns, metrics):

    with col:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==================================================
# DATASET PREVIEW AND ANALYTICS
# ==================================================

if dataset is not None:

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="section-title">Dataset preview</div>
        <div class="section-caption">
            Explore the records imported into your workspace.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        f"File: {st.session_state.get('dataset_name', 'Dataset')}"
    )

    st.dataframe(
        dataset.head(10),
        use_container_width=True,
        hide_index=True
    )

    # Dataset statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total rows", f"{len(dataset):,}")

    with col2:
        st.metric("Total columns", f"{len(dataset.columns):,}")

    with col3:
        missing_values = int(dataset.isnull().sum().sum())
        st.metric("Missing values", f"{missing_values:,}")


    # ==================================================
    # INTERACTIVE ANALYTICS
    # ==================================================

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="section-title">
            Analytics studio
        </div>
        <div class="section-caption">
            Discover patterns and explore your data visually.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    numeric_columns = dataset.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = dataset.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()


    # Category-based chart
    if numeric_columns and categorical_columns:

        config_col1, config_col2, config_col3 = st.columns(3)

        with config_col1:

            x_column = st.selectbox(
                "Category / X-axis",
                categorical_columns
            )

        with config_col2:

            y_column = st.selectbox(
                "Metric / Y-axis",
                numeric_columns
            )

        with config_col3:

            aggregation = st.selectbox(
                "Aggregation",
                ["Sum", "Average", "Count"]
            )


        # Group data
        if aggregation == "Sum":

            chart_data = (
                dataset.groupby(x_column)[y_column]
                .sum()
                .reset_index()
            )

        elif aggregation == "Average":

            chart_data = (
                dataset.groupby(x_column)[y_column]
                .mean()
                .reset_index()
            )

        else:

            chart_data = (
                dataset.groupby(x_column)[y_column]
                .count()
                .reset_index()
            )


        # Create bar chart
        fig = px.bar(
            chart_data,
            x=x_column,
            y=y_column,
            color=x_column,
            title=f"{aggregation} of {y_column} by {x_column}",
            color_discrete_sequence=[
                "#8B5CF6",
                "#22D3EE",
                "#6366F1",
                "#A78BFA",
                "#06B6D4"
            ],
            template="plotly_dark"
        )

        fig.update_traces(
            texttemplate="%{y:.2s}",
            textposition="outside"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(
                family="Arial",
                color="#CBD5E1"
            ),
            title_font_size=20,
            showlegend=False,
            height=450,
            margin=dict(
                l=20,
                r=20,
                t=60,
                b=30
            )
        )

        fig.update_traces(
            marker_line_width=0,
            hovertemplate=(
                x_column + ": %{x}<br>" +
                y_column + ": %{y:,.2f}" +
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "Your dataset needs at least one numeric "
            "and one categorical column to create "
            "a category-based chart."
        )


    # ==================================================
    # NUMERIC DISTRIBUTION
    # ==================================================

    if numeric_columns:

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            """
            <div class="section-title">
                Distribution explorer
            </div>
            <div class="section-caption">
                Understand how numerical values are distributed.
            </div>
            """,
            unsafe_allow_html=True
        )

        distribution_column = st.selectbox(
            "Select numerical column",
            numeric_columns,
            key="distribution_column"
        )

        histogram = px.histogram(
            dataset,
            x=distribution_column,
            nbins=20,
            title=f"Distribution of {distribution_column}",
            color_discrete_sequence=["#8B5CF6"],
            template="plotly_dark"
        )

        histogram.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1"),
            height=400,
            showlegend=False,
            margin=dict(
                l=20,
                r=20,
                t=60,
                b=30
            )
        )

        st.plotly_chart(
            histogram,
            use_container_width=True
        )

    else:

        st.info(
            "No numerical columns were found in this dataset."
        )


# ==================================================
# EMPTY WORKSPACE
# ==================================================

else:

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="section-title">
            Welcome to your intelligence workspace
        </div>
        <div class="section-caption">
            Upload your dataset to begin exploring,
            analysing and discovering insights.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.info(
        "Your workspace is ready. Upload a CSV or Excel "
        "dataset to unlock your analytics studio."
    )


# ==========================================
# AI ANALYST CHAT
# ==========================================

st.divider()

st.markdown(
    """
    <div class="section-heading">
        <h2>✦ AI Analyst</h2>
        <p>Ask questions. Discover insights. Understand your data.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Store conversation history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous messages
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_question = st.chat_input(
    "Ask something about your data..."
)

if user_question:

    # Display user's question
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })

    try:
        with st.spinner("NEXUS AI is analyzing your question..."):

            response = requests.post(
                "http://127.0.0.1:8000/ask",
                json={"question": user_question},
                timeout=120
            )

            response.raise_for_status()

            result = response.json()

            answer = result["answer"]

        # Save AI response
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

    except requests.exceptions.RequestException as error:

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": f"Unable to connect to the AI backend. Please check that FastAPI is running. Details: {error}"
        })

    st.rerun()