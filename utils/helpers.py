"""
WanderAI - Custom CSS & Utility Helpers
Provides premium dark-theme CSS injection and shared utility functions.
"""

import streamlit as st
from datetime import datetime


def inject_custom_css():
    """Inject premium custom CSS to transform Streamlit into a stunning dark-themed travel app."""
    st.markdown(
        """
    <style>
    /* ============================================
       WanderAI — Premium Dark Theme
       ============================================ */

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap');

    /* --- Root Variables --- */
    :root {
        --accent: #06b6d4;
        --accent-hover: #22d3ee;
        --accent2: #8b5cf6;
        --accent3: #f59e0b;
        --bg-dark: #0a0e1a;
        --bg-card: #111827;
        --bg-card-alt: #1a2035;
        --glass: rgba(17, 24, 39, 0.75);
        --glass-border: rgba(255, 255, 255, 0.06);
        --text: #f1f5f9;
        --text-dim: #94a3b8;
        --text-muted: #64748b;
        --success: #10b981;
        --warning: #f59e0b;
        --error: #ef4444;
        --gradient: linear-gradient(135deg, #06b6d4, #8b5cf6, #f59e0b);
        --radius: 12px;
        --radius-sm: 8px;
        --shadow: 0 4px 24px rgba(0, 0, 0, 0.35);
        --shadow-glow: 0 0 30px rgba(6, 182, 212, 0.12);
    }

    /* --- Hide Streamlit Defaults --- */
    #MainMenu, footer {visibility: hidden;}
    header[data-testid="stHeader"] {
        background-color: transparent !important;
    }
    .stDeployButton {display: none;}
    div[data-testid="stToolbar"] {display: none;}
    div[data-testid="stDecoration"] {display: none;}
    div[data-testid="stStatusWidget"] {display: none;}

    /* --- Global --- */
    .stApp {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', 'Inter', sans-serif !important;
    }

    /* --- Sidebar --- */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1117 0%, #111827 100%) !important;
        border-right: 1px solid var(--glass-border) !important;
    }

    section[data-testid="stSidebar"] .stMarkdown h1 {
        background: var(--gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 1.6rem;
        font-weight: 800;
        letter-spacing: -0.02em;
    }

    /* --- Buttons --- */
    .stButton > button {
        background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius-sm) !important;
        padding: 0.55rem 1.8rem !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        letter-spacing: 0.01em;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        box-shadow: 0 2px 12px rgba(6, 182, 212, 0.2) !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 24px rgba(6, 182, 212, 0.35) !important;
        filter: brightness(1.1);
    }

    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* Secondary buttons (in columns) */
    .secondary-btn .stButton > button {
        background: rgba(255, 255, 255, 0.06) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        box-shadow: none !important;
    }

    .secondary-btn .stButton > button:hover {
        background: rgba(255, 255, 255, 0.12) !important;
        border-color: var(--accent) !important;
        box-shadow: 0 0 12px rgba(6, 182, 212, 0.15) !important;
    }

    /* --- Inputs --- */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div,
    .stNumberInput > div > div > input {
        background-color: rgba(255, 255, 255, 0.04) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: var(--radius-sm) !important;
        color: var(--text) !important;
        transition: border-color 0.3s ease, box-shadow 0.3s ease !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 2px rgba(6, 182, 212, 0.15) !important;
    }

    /* --- Tabs --- */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: rgba(255, 255, 255, 0.03);
        border-radius: var(--radius);
        padding: 4px;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: var(--radius-sm) !important;
        color: var(--text-dim) !important;
        font-weight: 500;
        padding: 8px 20px;
        transition: all 0.25s ease;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.15), rgba(139, 92, 246, 0.15)) !important;
        color: var(--accent) !important;
    }

    .stTabs [data-baseweb="tab-highlight"] {
        background-color: var(--accent) !important;
    }

    /* --- Expander --- */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid var(--glass-border) !important;
        border-radius: var(--radius-sm) !important;
        font-weight: 600;
        transition: background 0.25s ease;
    }

    .streamlit-expanderHeader:hover {
        background: rgba(255, 255, 255, 0.06) !important;
    }

    /* --- Metrics --- */
    div[data-testid="stMetric"] {
        background: var(--glass) !important;
        border: 1px solid var(--glass-border) !important;
        border-radius: var(--radius) !important;
        padding: 1rem 1.2rem !important;
        backdrop-filter: blur(12px);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow: var(--shadow-glow);
    }

    div[data-testid="stMetric"] label {
        color: var(--text-dim) !important;
        font-size: 0.8rem !important;
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        color: var(--text) !important;
    }

    /* --- Chat Messages --- */
    .stChatMessage {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid var(--glass-border) !important;
        border-radius: var(--radius) !important;
        padding: 1rem !important;
        margin-bottom: 0.5rem !important;
        backdrop-filter: blur(8px);
    }

    /* --- Custom Card Component --- */
    .wanderai-card {
        background: linear-gradient(145deg, rgba(17, 24, 39, 0.9), rgba(26, 32, 53, 0.7));
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(12px);
        transition: all 0.35s cubic-bezier(0.25, 0.8, 0.25, 1);
        position: relative;
        overflow: hidden;
        transform-style: preserve-3d;
        perspective: 1000px;
    }

    .wanderai-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: var(--gradient);
        opacity: 0;
        transition: opacity 0.35s ease;
    }

    .wanderai-card:hover {
        transform: translateY(-8px) scale(1.02) translateZ(10px) rotateX(1deg) rotateY(1deg);
        box-shadow: 0 16px 36px rgba(0, 0, 0, 0.5), 0 0 25px rgba(6, 182, 212, 0.25);
        border-color: rgba(6, 182, 212, 0.3);
    }

    .wanderai-card:hover::before {
        opacity: 1;
    }

    .card-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.3rem;
        font-weight: 700;
        color: #f1f5f9;
        margin-bottom: 0.3rem;
    }

    .card-subtitle {
        font-size: 0.85rem;
        color: #94a3b8;
        margin-bottom: 0.8rem;
    }

    .card-description {
        font-size: 0.9rem;
        color: #cbd5e1;
        line-height: 1.6;
        margin-bottom: 1rem;
    }

    .card-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        margin-top: 0.8rem;
    }

    .card-tag {
        display: inline-block;
        background: rgba(6, 182, 212, 0.12);
        color: #06b6d4;
        font-size: 0.72rem;
        font-weight: 600;
        padding: 4px 10px;
        border-radius: 20px;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        border: 1px solid rgba(6, 182, 212, 0.15);
    }

    .card-budget {
        display: flex;
        align-items: center;
        gap: 8px;
        margin-top: 0.6rem;
        font-size: 0.82rem;
        color: #94a3b8;
    }

    .card-budget .amount {
        color: #10b981;
        font-weight: 700;
        font-family: 'Outfit', sans-serif;
    }

    /* --- Hero Section --- */
    .hero-container {
        text-align: center;
        padding: 3rem 0 2rem;
    }

    .hero-title {
        font-family: 'Outfit', sans-serif;
        font-size: clamp(2.5rem, 5vw, 4rem);
        font-weight: 800;
        background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 40%, #f59e0b 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        line-height: 1.15;
        margin-bottom: 0.8rem;
        animation: gradientShift 6s ease-in-out infinite;
        background-size: 200% 200%;
    }

    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }

    .hero-subtitle {
        font-size: 1.15rem;
        color: #94a3b8;
        max-width: 600px;
        margin: 0 auto 2rem;
        line-height: 1.7;
    }

    /* --- Feature Cards on Home --- */
    .feature-card {
        background: linear-gradient(145deg, rgba(17, 24, 39, 0.8), rgba(26, 32, 53, 0.6));
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 1.8rem 1.5rem;
        text-align: center;
        transition: all 0.35s ease;
        min-height: 200px;
    }

    .feature-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3), var(--shadow-glow);
        border-color: rgba(6, 182, 212, 0.2);
    }

    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 0.8rem;
        display: block;
    }

    .feature-title {
        font-family: 'Outfit', sans-serif;
        font-size: 1.1rem;
        font-weight: 700;
        color: #f1f5f9;
        margin-bottom: 0.5rem;
    }

    .feature-desc {
        font-size: 0.85rem;
        color: #94a3b8;
        line-height: 1.6;
    }

    /* --- Destination Detail --- */
    .dest-detail-header {
        font-family: 'Outfit', sans-serif;
        font-size: 2rem;
        font-weight: 800;
        margin-bottom: 0.4rem;
    }

    .dest-detail-country {
        font-size: 1rem;
        color: #94a3b8;
        margin-bottom: 1.5rem;
    }

    .highlight-item {
        background: rgba(255, 255, 255, 0.03);
        border-left: 3px solid #06b6d4;
        padding: 0.7rem 1rem;
        margin-bottom: 0.5rem;
        border-radius: 0 8px 8px 0;
        font-size: 0.9rem;
        color: #cbd5e1;
        transition: background 0.25s ease;
    }

    .highlight-item:hover {
        background: rgba(6, 182, 212, 0.06);
    }

    /* --- Budget Breakdown --- */
    .budget-card {
        background: linear-gradient(145deg, rgba(17, 24, 39, 0.9), rgba(26, 32, 53, 0.7));
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
    }

    .budget-total {
        font-family: 'Outfit', sans-serif;
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #10b981, #06b6d4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .budget-label {
        font-size: 0.85rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-top: 0.3rem;
    }

    /* --- Itinerary Timeline --- */
    .day-header {
        font-family: 'Outfit', sans-serif;
        font-size: 1.2rem;
        font-weight: 700;
        color: #06b6d4;
        padding: 0.6rem 0;
        border-bottom: 2px solid rgba(6, 182, 212, 0.2);
        margin-bottom: 0.8rem;
    }

    .activity-item {
        display: flex;
        gap: 12px;
        padding: 0.8rem;
        background: rgba(255, 255, 255, 0.02);
        border-radius: 10px;
        margin-bottom: 0.5rem;
        border: 1px solid rgba(255, 255, 255, 0.03);
        transition: all 0.25s ease;
    }

    .activity-item:hover {
        background: rgba(6, 182, 212, 0.04);
        border-color: rgba(6, 182, 212, 0.1);
    }

    .activity-time {
        color: #f59e0b;
        font-weight: 600;
        font-size: 0.82rem;
        min-width: 65px;
        font-family: 'Outfit', sans-serif;
    }

    .activity-name {
        color: #f1f5f9;
        font-weight: 500;
    }

    /* --- Cultural Guide --- */
    .phrase-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 0.8rem 1rem;
        margin-bottom: 0.4rem;
    }

    .phrase-local {
        font-size: 1.1rem;
        font-weight: 600;
        color: #f59e0b;
    }

    .phrase-english {
        font-size: 0.85rem;
        color: #94a3b8;
    }

    /* --- Status badge --- */
    .status-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .badge-green {
        background: rgba(16, 185, 129, 0.12);
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.2);
    }

    .badge-amber {
        background: rgba(245, 158, 11, 0.12);
        color: #f59e0b;
        border: 1px solid rgba(245, 158, 11, 0.2);
    }

    .badge-red {
        background: rgba(239, 68, 68, 0.12);
        color: #ef4444;
        border: 1px solid rgba(239, 68, 68, 0.2);
    }

    .badge-blue {
        background: rgba(6, 182, 212, 0.12);
        color: #06b6d4;
        border: 1px solid rgba(6, 182, 212, 0.2);
    }

    /* --- Divider --- */
    .gradient-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(6, 182, 212, 0.3), rgba(139, 92, 246, 0.3), transparent);
        border: none;
        margin: 2rem 0;
    }

    /* --- Scrollbar --- */
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: #334155; border-radius: 10px; }
    ::-webkit-scrollbar-thumb:hover { background: #475569; }

    /* --- Animations --- */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.6; }
    }

    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-8px); }
    }

    .animate-fade-in {
        animation: fadeInUp 0.6s ease forwards;
    }

    .animate-float {
        animation: float 4s ease-in-out infinite;
    }

    /* --- Responsive --- */
    @media (max-width: 768px) {
        .hero-title { font-size: 2rem !important; }
        .hero-subtitle { font-size: 0.95rem; }
        .wanderai-card { padding: 1rem; }
    }
    </style>
    """,
        unsafe_allow_html=True,
    )


def render_card(title: str, subtitle: str = "", description: str = "", tags: list = None, budget: str = "", extra_html: str = "") -> str:
    """Generate HTML for a styled destination card."""
    tags_html = ""
    if tags:
        tags_html = '<div class="card-tags">' + "".join(
            f'<span class="card-tag">{tag}</span>' for tag in tags
        ) + "</div>"

    budget_html = ""
    if budget:
        budget_html = f'<div class="card-budget">From <span class="amount">{budget}</span>/day</div>'

    return f"""
    <div class="wanderai-card">
        <div class="card-title">{title}</div>
        {f'<div class="card-subtitle">{subtitle}</div>' if subtitle else ''}
        {f'<div class="card-description">{description}</div>' if description else ''}
        {tags_html}
        {budget_html}
        {extra_html}
    </div>
    """


def render_feature_card(icon: str, title: str, description: str) -> str:
    """Generate HTML for a feature card on the landing page."""
    return f"""
    <div class="feature-card">
        <span class="feature-icon">{icon}</span>
        <div class="feature-title">{title}</div>
        <div class="feature-desc">{description}</div>
    </div>
    """


def render_gradient_divider() -> str:
    """Return an HTML gradient divider."""
    return '<div class="gradient-divider"></div>'


def format_currency(amount: float, currency: str = "$") -> str:
    """Format a number as currency string."""
    return f"{currency}{amount:,.0f}"


def get_greeting() -> str:
    """Get a time-based greeting."""
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"


def render_badge(text: str, color: str = "blue") -> str:
    """Render a colored status badge."""
    return f'<span class="status-badge badge-{color}">{text}</span>'


def render_sidebar():
    """Render a unified settings and navigation sidebar across all pages."""
    with st.sidebar:
        st.markdown("# 🌍 WanderAI")
        st.markdown(
            '<p style="color: #94a3b8; font-size: 0.85rem; margin-top: -0.8rem;">Your AI Travel Companion</p>',
            unsafe_allow_html=True,
        )

        st.markdown(render_gradient_divider(), unsafe_allow_html=True)

        # API Provider Configuration
        st.markdown("#### ⚙️ Settings")
        provider_options = ["Google Gemini", "Groq AI"]
        
        # Read keys from Streamlit secrets if available (for deployment default key hosting)
        sec_gemini = ""
        sec_groq = ""
        try:
            sec_gemini = st.secrets.get("GEMINI_API_KEY", "")
        except Exception:
            pass
        try:
            sec_groq = st.secrets.get("GROQ_API_KEY", "")
        except Exception:
            pass

        # Initialize provider-specific key storage
        if "gemini_api_key" not in st.session_state:
            st.session_state["gemini_api_key"] = sec_gemini
        if "groq_api_key" not in st.session_state:
            st.session_state["groq_api_key"] = sec_groq
            
        # Determine default provider dynamically based on available secrets
        default_provider = "Google Gemini"
        if sec_groq and not sec_gemini:
            default_provider = "Groq AI"
            
        if "api_provider" not in st.session_state:
            st.session_state["api_provider"] = default_provider

        if "api_key" not in st.session_state:
            st.session_state["api_key"] = sec_gemini if st.session_state["api_provider"] == "Google Gemini" else sec_groq
            if st.session_state["api_provider"] == "Groq AI" and "model_name" not in st.session_state:
                st.session_state["model_name"] = "llama-3.3-70b-versatile"
            elif "model_name" not in st.session_state:
                st.session_state["model_name"] = "gemini-2.0-flash"

        current_provider = st.session_state["api_provider"]
        provider_index = provider_options.index(current_provider) if current_provider in provider_options else 0
        
        selected_provider = st.selectbox(
            "API Provider",
            options=provider_options,
            index=provider_index,
        )
        
        # If provider changed, update provider, defaults, and reload keys
        if selected_provider != current_provider:
            st.session_state["api_provider"] = selected_provider
            if selected_provider == "Google Gemini":
                st.session_state["model_name"] = "gemini-2.0-flash"
                st.session_state["api_key"] = st.session_state.get("gemini_api_key", "")
            else:
                st.session_state["model_name"] = "llama-3.3-70b-versatile"
                st.session_state["api_key"] = st.session_state.get("groq_api_key", "")
            st.rerun()

        # Key Help/Placeholder depending on selection
        if selected_provider == "Google Gemini":
            key_label = "Gemini API Key"
            key_help = "Get a free Gemini API key from Google AI Studio (https://aistudio.google.com/apikey)"
            placeholder = "AIzaSy..."
            model_options = {
                "Gemini 2.0 Flash (Fastest)": "gemini-2.0-flash",
                "Gemini 1.5 Flash (Alternative)": "gemini-1.5-flash",
                "Gemini 1.5 Pro (High Reasoning)": "gemini-1.5-pro",
            }
            default_model = "gemini-2.0-flash"
            current_key_val = st.session_state.get("gemini_api_key", "")
        else: # Groq
            key_label = "Groq API Key"
            key_help = "Get a Groq API key from Groq Console (https://console.groq.com/keys)"
            placeholder = "gsk_..."
            model_options = {
                "Llama 3.3 70B (High Quality)": "llama-3.3-70b-versatile",
                "Llama 3.1 8B (Super Fast)": "llama-3.1-8b-instant",
            }
            default_model = "llama-3.3-70b-versatile"
            current_key_val = st.session_state.get("groq_api_key", "")

        api_key_input = st.text_input(
            key_label,
            type="password",
            value=current_key_val,
            placeholder=placeholder,
            help=key_help,
        )
        
        if api_key_input:
            api_key_input = api_key_input.strip()
            
            # Auto-detect format to prevent provider/key mismatches
            if api_key_input.startswith("gsk_") and selected_provider != "Groq AI":
                st.session_state["groq_api_key"] = api_key_input
                st.session_state["gemini_api_key"] = ""
                st.session_state["api_key"] = api_key_input
                st.session_state["api_provider"] = "Groq AI"
                st.session_state["model_name"] = "llama-3.3-70b-versatile"
                st.rerun()
            elif api_key_input.startswith("AIzaSy") and selected_provider != "Google Gemini":
                st.session_state["gemini_api_key"] = api_key_input
                st.session_state["groq_api_key"] = ""
                st.session_state["api_key"] = api_key_input
                st.session_state["api_provider"] = "Google Gemini"
                st.session_state["model_name"] = "gemini-2.0-flash"
                st.rerun()
            else:
                if selected_provider == "Google Gemini":
                    st.session_state["gemini_api_key"] = api_key_input
                else:
                    st.session_state["groq_api_key"] = api_key_input
                st.session_state["api_key"] = api_key_input
                
            st.markdown(
                f'<span class="status-badge badge-green">✓ {selected_provider} Key Set</span>',
                unsafe_allow_html=True,
            )
        else:
            if selected_provider == "Google Gemini":
                st.session_state["gemini_api_key"] = ""
            else:
                st.session_state["groq_api_key"] = ""
            st.session_state["api_key"] = ""
            st.markdown(
                '<span class="status-badge badge-amber">⚠ No API Key</span>',
                unsafe_allow_html=True,
            )
            st.caption(f"Some features require an API key to work. Clear it to use Demo Mode.")

        # Model Selection Configuration
        current_model = st.session_state.get("model_name", default_model)
        
        # If the current model is from the other provider, reset to default
        if current_model not in model_options.values():
            current_model = default_model
            
        default_index = 0
        for i, val in enumerate(model_options.values()):
            if val == current_model:
                default_index = i
                break
                
        selected_model_label = st.selectbox(
            "AI Model",
            options=list(model_options.keys()),
            index=default_index,
            help="Choose the model. If you encounter quota limits, try switching models/providers."
        )
        st.session_state["model_name"] = model_options[selected_model_label]

        st.markdown(render_gradient_divider(), unsafe_allow_html=True)

        # Quick Links
        st.markdown("#### 🧭 Quick Links")
        st.page_link("app.py", label="🏠 Home", icon=None)
        st.page_link("pages/1_Trip_Planner.py", label="🗺️ Trip Planner")
        st.page_link("pages/2_Explore.py", label="🏛️ Explore Destinations")
        st.page_link("pages/3_My_Trips.py", label="📋 My Trips")
        st.page_link("pages/4_Budget.py", label="💰 Budget Estimator")
        st.page_link("pages/5_Culture.py", label="🌐 Culture Guide")

        st.markdown(render_gradient_divider(), unsafe_allow_html=True)

        st.markdown(
            '<p style="color: #64748b; font-size: 0.75rem; text-align: center;">Built with Streamlit & Gemini AI</p>',
            unsafe_allow_html=True,
        )


def generate_mock_itinerary(location: str) -> str:
    """Generate a realistic mock itinerary for any location in the world (fallback for Demo Mode)."""
    loc = location.strip().title()
    
    # Specific mock data for Kerala
    if "kerala" in loc.lower():
        return """## 🌴 5-Day Kerala Backwaters & Hills Itinerary (Demo Mode)

Welcome to Kerala, India's serene "God's Own Country." Here is your simulated 5-day itinerary.

### 📅 Day 1: Arrival in Cochin & Fort Kochi Sightseeing
* **Morning**: Arrive at Cochin International Airport. Check into your heritage hotel in Fort Kochi.
* **Lunch**: Savor traditional Kerala fish curry meals served on a banana leaf at a local diner. (Est. Cost: ₹250 / $3)
* **Afternoon**: Take a stroll to see the historic Chinese Fishing Nets, St. Francis Church, and Santa Cruz Basilica.
* **Evening**: Attend a breathtaking Kathakali dance performance at the Kathakali Centre. (Est. Cost: ₹400 / $5)
* 💡 *Pro Tip*: Tuk-tuks are the best way to navigate Fort Kochi's narrow streets.

### 📅 Day 2: Munnar Tea Hills
* **Morning**: Drive from Cochin to Munnar (approx. 4 hours), passing by Cheeyappara and Valara waterfalls.
* **Lunch**: Eat hot, spiced parottas with vegetable kurma at a roadside café. (Est. Cost: ₹150 / $2)
* **Afternoon**: Visit the tea plantations and the Tata Tea Museum. Take beautiful photos in the emerald tea estates.
* **Evening**: Relax in Munnar town and shop for fresh spices, cardamom, cinnamon, and homemade chocolates.

### 📅 Day 3: Alleppey Houseboat Experience
* **Morning**: Drive down to Alleppey (Alappuzha) to board your private luxury houseboat by noon.
* **Lunch**: Traditional Sadya lunch served fresh by the onboard chef as you float along the Vembanad Lake.
* **Afternoon**: Cruise through the narrow palm-fringed canals. Wave to locals and watch village life.
* **Evening**: Houseboat anchors in the backwaters. Enjoy a candlelight dinner of Pearl Spot fish (Karimeen Pollichathu) under the stars.

### 📅 Day 4: Wildlife & Spices in Thekkady
* **Morning**: Travel to Thekkady (Periyar National Park). Check into your jungle resort.
* **Lunch**: Enjoy a fresh South Indian buffet. (Est. Cost: ₹350 / $4)
* **Afternoon**: Take a guided spice plantation tour to learn how black pepper, vanilla, and nutmeg grow.
* **Evening**: Take a boat safari on Periyar Lake to spot wild elephants, deer, and exotic birds.

### 📅 Day 5: Departure from Cochin
* **Morning**: Return drive to Cochin. Stop at local shops to buy banana chips and spices.
* **Afternoon**: Transfer to airport for your flight back home.
"""

    # Specific mock data for Goa
    elif "goa" in loc.lower():
        return """## 🌊 5-Day Sun, Sand & Spice Goa Itinerary (Demo Mode)

Welcome to Goa, India's coastal paradise. Here is your simulated 5-day itinerary.

### 📅 Day 1: North Goa Beaches & Sunset
* **Morning**: Arrive in Goa. Check into your beach resort near Candolim or Calangute.
* **Lunch**: Eat fresh prawns and fish vindaloo at a beach shack. (Est. Cost: ₹500 / $6)
* **Afternoon**: Relax at Calangute Beach or try water sports like parasailing.
* **Evening**: Watch the sunset at Curlies shack in Anjuna, followed by live music.

### 📅 Day 2: Old Goa Heritage & Churches
* **Morning**: Explore the UNESCO World Heritage churches of Old Goa, including Basilica of Bom Jesus.
* **Lunch**: Goan-Portuguese fusion lunch in Panaji (Fontainhas Latin Quarter). (Est. Cost: ₹600 / $8)
* **Afternoon**: Walk through the colorful streets of Fontainhas and photograph the yellow villas.
* **Evening**: Take a relaxing sunset cruise on the Mandovi River with traditional Goan folk dances.

### 📅 Day 3: Spice Plantations & Waterfall
* **Morning**: Visit the Dudhsagar Waterfalls (one of India's tallest waterfalls) and enjoy a jeep safari.
* **Lunch**: Traditional Goan buffet at the Sahakari Spice Farm. (Est. Cost: ₹400 / $5)
* **Afternoon**: Walk through the spice plantation and enjoy an elephant ride or wash.
* **Evening**: Return to your resort and unwind.
"""

    # Generic Indian State / Location fallback
    elif any(state in loc.lower() for state in ["india", "delhi", "mumbai", "rajasthan", "jaipur", "bengaluru", "karnataka", "chennai", "tamil nadu", "hyderabad", "telangana", "agra"]):
        return f"""## 🕌 5-Day {loc} Cultural Tour Itinerary (Demo Mode)

Explore the colorful heritage, bustling markets, and historic architecture of **{loc}**, India.

### 📅 Day 1: Welcome & Street Flavors
* **Morning**: Arrive at your destination in {loc}. Check in and unwind.
* **Lunch**: Enjoy a traditional thali offering a variety of local curries and fresh breads. (Est. Cost: ₹300 / $4)
* **Afternoon**: Tour a prominent local palace, fort, or museum.
* **Evening**: Head to a local market bazaar to buy souvenirs and try street snacks like samosas and chaat.
* 💡 *Pro Tip*: Always drink bottled water and carry wet wipes!

### 📅 Day 2: Monuments & History
* **Morning**: Visit the most famous landmark in the area (e.g. historical temple or monument).
* **Lunch**: Sample local specialities at a traditional courtyard restaurant.
* **Afternoon**: Walk through old town alleyways and capture vibrant local life.
* **Evening**: Watch a local puppet show or light and sound show depicting the history of {loc}.
"""

    # Default generic international fallback
    return f"""## 🗺️ 5-Day {loc} Adventure Itinerary (Demo Mode)

Discover the best of **{loc}** with this curated 5-day travel schedule.

### 📅 Day 1: City Highlights & Panoramic Views
* **Morning**: Arrive in {loc}. Check into your hotel and get oriented.
* **Lunch**: Grab a quick bite at a popular local café. (Est. Cost: $12)
* **Afternoon**: Join a guided walking tour of the historic city center.
* **Evening**: Head to a famous rooftop bar or scenic overlook for sunset photos and dinner.
* 💡 *Pro Tip*: Use public transit maps to get around easily and save budget!

### 📅 Day 2: Arts, Culture & Museums
* **Morning**: Visit the city's main art gallery or historical museum.
* **Lunch**: Try authentic local street food at a nearby market square. (Est. Cost: $8)
* **Afternoon**: Explore a trendy neighborhood filled with boutique shops and murals.
* **Evening**: Attend a theater production or visit a live music lounge.
"""


def generate_mock_budget(location: str, days: int, style: str, travelers: int) -> str:
    """Generate a realistic mock budget breakdown (fallback for Demo Mode)."""
    loc = location.strip().title()
    
    # Base daily rates depending on style and destination
    is_india = any(k in loc.lower() for k in ["india", "kerala", "goa", "delhi", "mumbai", "jaipur", "rajasthan", "agra"])
    
    if style == "Budget / Backpacker":
        daily_accommodation = 15 if is_india else 35
        daily_food = 8 if is_india else 20
        daily_transport = 5 if is_india else 10
        daily_activities = 6 if is_india else 15
        daily_misc = 4 if is_india else 10
        flight_cost = 200 if is_india else 600
    elif style == "Mid-Range":
        daily_accommodation = 45 if is_india else 90
        daily_food = 20 if is_india else 45
        daily_transport = 15 if is_india else 25
        daily_activities = 15 if is_india else 35
        daily_misc = 10 if is_india else 25
        flight_cost = 350 if is_india else 900
    else: # Luxury
        daily_accommodation = 120 if is_india else 250
        daily_food = 50 if is_india else 110
        daily_transport = 40 if is_india else 75
        daily_activities = 35 if is_india else 80
        daily_misc = 30 if is_india else 60
        flight_cost = 700 if is_india else 1800

    accommodation_total = daily_accommodation * max(1, days - 1) * travelers
    food_total = daily_food * days * travelers
    transport_total = daily_transport * days * travelers
    activities_total = daily_activities * days * travelers
    misc_total = daily_misc * days * travelers
    flights_total = flight_cost * travelers
    
    grand_total = accommodation_total + food_total + transport_total + activities_total + misc_total + flights_total
    
    currency_symbol = "₹" if is_india else "$"
    exchange_rate = 83.0 if is_india else 1.0
    
    usd_tag = " (INR equivalents)" if is_india else " USD"
    
    return f"""## 💰 Estimated Budget for {loc}: {currency_symbol}{grand_total:,.0f}{usd_tag}

### Category Breakdown (for {travelers} traveler{'s' if travelers > 1 else ''}, {days} days):
- ✈️ Flights: {currency_symbol}{flights_total:,.0f}
- 🏨 Accommodation: {currency_symbol}{accommodation_total:,.0f} ({currency_symbol}{daily_accommodation:,.0f}/night)
- 🍽️ Food & Dining: {currency_symbol}{food_total:,.0f} ({currency_symbol}{daily_food:,.0f}/day)
- 🚇 Local Transport: {currency_symbol}{transport_total:,.0f}
- 🎭 Activities & Attractions: {currency_symbol}{activities_total:,.0f}
- 🛒 Shopping & Misc: {currency_symbol}{misc_total:,.0f}

### Money-Saving Tips:
1. Book travel tickets and overnight accommodation at least 4-6 weeks in advance.
2. Use public transport, trains, or local ride-sharing apps instead of private airport taxis.
3. Eat at authentic local food hubs and street stalls rather than tourist-heavy restaurants.
"""


def generate_mock_culture(location: str) -> str:
    """Generate a realistic mock culture guide (fallback for Demo Mode)."""
    loc = location.strip().title()
    is_india = any(k in loc.lower() for k in ["india", "kerala", "goa", "delhi", "mumbai", "jaipur", "rajasthan", "agra"])
    
    if is_india or "kerala" in loc.lower() or "goa" in loc.lower():
        return f"""## 🌐 {loc} Cultural Etiquette & Phrases (Demo Mode)

### 🗣️ Essential Phrases
* **Namaste** (nuh-muh-stay) — Hello / Greeting
* **Dhanyavaad** (dhun-yuh-vaad) — Thank you
* **Aap kaise hain?** (aap kai-say hain) — How are you?
* **Yeh kitne ka hai?** (yeh kit-nay ka hai) — How much is this?
* **Pani** (pah-nee) — Water
* **Shukriya** (shook-ree-yuh) — Thank you (Urdu/Hindi)

### 🤝 Do's & Don'ts
* ✅ **Do**: Remove your shoes before entering any religious place or a local home.
* ✅ **Do**: Use your right hand for eating, shaking hands, and passing objects.
* ✅ **Do**: Dress modestly, keeping shoulders and knees covered in public settings.
* ❌ **Don't**: Point your feet or shoe soles at anyone or any sacred deity.
* ❌ **Don't**: Hold hands or show public displays of affection in conservative areas.
* ❌ **Don't**: Feel pressured to tip excessively; 10% at sit-down restaurants is plenty.
"""
    
    return f"""## 🌐 {loc} Cultural Etiquette & Phrases (Demo Mode)

### 🗣️ Essential Phrases
* **Hello** (hel-low) — Welcome / Greeting
* **Thank you** (thank yoo) — Expression of gratitude
* **Please** (pleez) — Polite request
* **How much?** (how much) — Asking for the price
* **Excuse me** (ek-skyooz mee) — Pardon me / Getting attention

### 🤝 Do's & Don'ts
* ✅ **Do**: Greet locals with a warm smile and a polite nod or handshake.
* ✅ **Do**: Respect local heritage sites by staying on designated paths.
* ✅ **Do**: Keep trash in your bag until you find a waste bin.
* ❌ **Don't**: Take photos of locals without asking for their permission first.
* ❌ **Don't**: Speak loudly on public transportation or in religious sanctuaries.
* ❌ **Don't**: Throw garbage or litter on the streets.
"""


def generate_mock_destination(name: str) -> dict:
    """Generate a structured destination dictionary for any location in the world (Demo Mode fallback)."""
    name = name.strip().title()
    
    # Check if it's Kerala
    if "kerala" in name.lower():
        return {
            "id": "kerala",
            "name": "Kerala",
            "country": "India",
            "emoji": "🌴",
            "region": "Asia",
            "description": "Known as 'God's Own Country,' Kerala is a tropical paradise in South India, famous for its tranquil backwaters, mist-shrouded hill stations, wild elephant reserves, and aromatic spice plantations.",
            "tags": ["nature", "culture", "wellness", "food"],
            "best_time": "September to March (cool and dry)",
            "avg_budget": {"budget": 25, "mid_range": 60, "luxury": 180},
            "currency": "INR (₹)",
            "language": "Malayalam / English",
            "highlights": [
                "Alleppey Backwaters Cruise — sleep in a traditional thatched houseboat",
                "Munnar Tea Hills — walk through scenic green tea plantations",
                "Periyar National Park — spot wild elephants on a lake boat safari",
                "Fort Kochi — see historic Chinese fishing nets and colonial architecture",
                "Varkala Beach — dramatic red cliffs meeting the Arabian Sea",
                "Kathakali Performance — classical dance-drama with vibrant makeup"
            ]
        }
    
    # Check if it's Goa
    elif "goa" in name.lower():
        return {
            "id": "goa",
            "name": "Goa",
            "country": "India",
            "emoji": "🌊",
            "region": "Asia",
            "description": "India's pocket-sized paradise, Goa is famous for its golden sand beaches, colonial Portuguese architecture, colorful flea markets, and vibrant seaside shacks serving delicious vindaloo.",
            "tags": ["beach", "nightlife", "history", "food"],
            "best_time": "November to February (pleasant beach weather)",
            "avg_budget": {"budget": 30, "mid_range": 75, "luxury": 200},
            "currency": "INR (₹)",
            "language": "Konkani / English / Hindi",
            "highlights": [
                "Baga & Calangute Beaches — bustling centers of water sports and shacks",
                "Basilica of Bom Jesus — historic 16th-century church holding St. Francis Xavier's remains",
                "Fontainhas Quarter — wander the colorful Latin Quarter in Panaji",
                "Dudhsagar Waterfalls — majestic four-tiered waterfall in Bhagwan Mahavir Sanctuary",
                "Anjuna Flea Market — lively Wednesday shopping bazaar by the sea",
                "Spice Plantation Buffet — enjoy traditional Goan curry and elephant wash tours"
            ]
        }
        
    # Check if it's India
    elif "india" in name.lower():
        return {
            "id": "india",
            "name": "India",
            "country": "India",
            "emoji": "🇮🇳",
            "region": "Asia",
            "description": "A land of incredible diversity, India stretches from the snow-peaked Himalayas to the tropical beaches of the south, offering a kaleidoscope of ancient forts, vibrant festivals, and world-class cuisine.",
            "tags": ["culture", "history", "food", "nature"],
            "best_time": "October to March (cool winter months)",
            "avg_budget": {"budget": 20, "mid_range": 50, "luxury": 150},
            "currency": "INR (₹)",
            "language": "Hindi / English / 22 official languages",
            "highlights": [
                "Taj Mahal (Agra) — the world-famous marble monument of love",
                "Jaipur Pink City — historical palaces, Amber Fort, and heritage bazaars",
                "Kerala Backwaters — drift past coconut groves on a houseboat",
                "Varanasi Ghats — witness evening spiritual prayer ceremonies on the Ganges",
                "Himalayan Ladakh — high-altitude cold deserts and turquoise lakes",
                "Mumbai Skyline — explore India's bustling financial capital by the sea"
            ]
        }
        
    # Default generic international fallback
    return {
        "id": name.lower().replace(" ", "_"),
        "name": name,
        "country": name,
        "emoji": "📍",
        "region": "Global",
        "description": f"Explore the scenic vistas, rich historic monuments, and local culinary traditions of {name}. A beautiful location ready to be discovered.",
        "tags": ["adventure", "culture", "nature"],
        "best_time": "Spring or Autumn (moderate weather)",
        "avg_budget": {"budget": 50, "mid_range": 120, "luxury": 350},
        "currency": "Local / USD ($)",
        "language": "Local Language / English",
        "highlights": [
            "Historic Center — explore ancient streets and architectural landmarks",
            "Local Market — taste street food and browse artisan crafts",
            "Scenic Viewpoint — take in panoramic vistas of the surrounding landscape",
            "Museum of History — understand the heritage and origins of the region",
            "Nature Reserve — discover local flora and fauna on hiking trails"
        ]
    }



