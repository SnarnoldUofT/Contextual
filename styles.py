
import streamlit as st


def apply_styles():

    st.markdown("""
    <style>

    .stApp {
        background-color: #101114;
    }

    [data-testid="stSidebar"] {
        background-color: #191B20;
        border-right: 1px solid #292C34;
    }

    .block-container {
        max-width: 1000px;
        padding-top: 2.5rem;
        padding-bottom: 2rem;
    }

    .brand {
        font-size: 29px;
        font-weight: 700;
        letter-spacing: -1.5px;
        color: #E8E9ED;
        margin-bottom: 4px;
    }

    .brand-accent {
        color: #A5B4FC;
    }

    .hero {
        text-align: center;
        padding: 55px 10px 35px;
    }

    .hero-symbol {
        font-size: 58px;
        color: #A5B4FC;
        margin-bottom: 18px;
    }

    .hero-title {
        font-size: clamp(30px, 5vw, 44px);
        font-weight: 650;
        letter-spacing: -1.8px;
        color: #F1F2F5;
        line-height: 1.2;
    }

    .hero-subtitle {
        font-size: 16px;
        color: #969BA8;
        margin-top: 15px;
    }

    .feature-card {
        background: #191B20;
        border: 1px solid #30333D;
        border-radius: 14px;
        padding: 22px;
        min-height: 115px;
        margin-bottom: 10px;
    }

    .feature-title {
        font-size: 15px;
        font-weight: 600;
        color: #E8E9ED;
        margin-bottom: 8px;
    }

    .feature-description {
        font-size: 13px;
        color: #969BA8;
        line-height: 1.5;
    }

    .feature-icon {
        font-size: 21px;
        color: #A5B4FC;
        margin-bottom: 10px;
    }

    .stButton > button {
        border-radius: 10px;
        font-weight: 500;
        transition: 0.2s;
    }

    [data-testid="stChatMessage"] {
        border-radius: 14px;
        padding: 16px;
    }

    [data-testid="stChatInput"] {
        border-radius: 16px;
    }

    [data-testid="stFileUploader"] {
        border-radius: 12px;
    }

    [data-testid="stExpander"] {
        border-radius: 12px;
    }

    </style>
    """, unsafe_allow_html=True)


def render_home():

    st.markdown("""
    <div class="hero">
        <div class="hero-symbol">◈</div>
        <div class="hero-title">
            Think beyond the prompt.
        </div>
        <div class="hero-subtitle">
            Your knowledge. Your questions. In context.
        </div>
    </div>
    """, unsafe_allow_html=True)

    features = [
        (
            "▤",
            "Explore documents",
            "Upload PDFs and discover insights with source citations."
        ),
        (
            "⌘",
            "Write and debug code",
            "Explore programming concepts and solve technical problems."
        ),
        (
            "◎",
            "Learn something new",
            "Break down complex topics into clear explanations."
        ),
        (
            "✧",
            "Explore an idea",
            "Brainstorm, research and turn curiosity into understanding."
        )
    ]

    columns = st.columns(2)

    for i, (icon, title, description) in enumerate(features):

        with columns[i % 2]:

            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <div class="feature-title">{title}</div>
                <div class="feature-description">
                    {description}
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.caption(
        "AI-generated responses may contain errors. "
        "Verify important information."
    )
