"""
WanderAI — AI-Powered Travel Guide
Main landing page with hero section, feature overview, and popular destinations.
"""

import streamlit as st
from utils.helpers import (
    inject_custom_css,
    render_feature_card,
    render_card,
    render_gradient_divider,
    get_greeting,
    format_currency,
    render_sidebar,
)
from utils.data import DESTINATIONS

# ── Page Config ─────────────────────────────────────────────────
st.set_page_config(
    page_title="WanderAI — AI Travel Guide",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ──────────────────────────────────────────────────
inject_custom_css()

# ── Sidebar ─────────────────────────────────────────────────────
render_sidebar()



# ── Hero Section ────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-title">Explore the World<br>with AI</div>
        <div class="hero-subtitle">
            Your intelligent travel companion that crafts personalized itineraries,
            discovers hidden gems, and makes every trip unforgettable.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Quick Search Bar
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    search_query = st.text_input(
        "search_hero",
        placeholder="Where do you want to go? (e.g., '5 days in Tokyo for food lovers')",
        label_visibility="collapsed",
        key="hero_search",
    )
    if search_query:
        st.session_state["planner_query"] = search_query
        st.switch_page("pages/1_Trip_Planner.py")

st.markdown("<br>", unsafe_allow_html=True)

# ── Feature Cards ───────────────────────────────────────────────
st.markdown(render_gradient_divider(), unsafe_allow_html=True)

cols = st.columns(4)

features = [
    ("🗺️", "AI Trip Planner", "Describe your dream trip and get a personalized day-by-day itinerary in seconds.", "pages/1_Trip_Planner.py"),
    ("🏛️", "Explore Destinations", "Discover 10+ curated destinations with AI-powered insights and local tips.", "pages/2_Explore.py"),
    ("💰", "Budget Estimator", "Get accurate cost breakdowns for flights, hotels, food, and activities.", "pages/4_Budget.py"),
    ("🌐", "Culture Guide", "Learn essential phrases, customs, do's & don'ts for any destination.", "pages/5_Culture.py"),
]

for col, (icon, title, desc, page_path) in zip(cols, features):
    with col:
        st.markdown(render_feature_card(icon, title, desc), unsafe_allow_html=True)
        if st.button(f"Open {title} →", key=f"nav_{title.lower().replace(' ', '_')}", use_container_width=True):
            st.switch_page(page_path)

st.markdown("<br>", unsafe_allow_html=True)

# ── Popular Destinations ────────────────────────────────────────
st.markdown(render_gradient_divider(), unsafe_allow_html=True)

st.markdown(
    """
    <div style="text-align: center; margin-bottom: 1.5rem;">
        <h2 style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 2rem;">
            🌎 Popular Destinations
        </h2>
        <p style="color: #94a3b8; font-size: 0.95rem;">
            Curated picks loved by travelers worldwide
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Show 4 destinations per row, 2 rows
for row_start in range(0, min(8, len(DESTINATIONS)), 4):
    cols = st.columns(4)
    for i, col in enumerate(cols):
        idx = row_start + i
        if idx < len(DESTINATIONS):
            dest = DESTINATIONS[idx]
            with col:
                st.markdown(
                    render_card(
                        title=f"{dest['emoji']} {dest['name']}",
                        subtitle=dest["country"],
                        description=dest["description"][:120] + "...",
                        tags=dest["tags"][:3],
                        budget=format_currency(dest["avg_budget"]["budget"]),
                    ),
                    unsafe_allow_html=True,
                )
                if st.button(f"Explore {dest['name']} →", key=f"view_dest_{dest['id']}", use_container_width=True):
                    st.session_state["active_destination"] = dest
                    st.switch_page("pages/Destination_Detail.py")


# View All Button
col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    if st.button("🔍 Explore All Destinations", use_container_width=True):
        st.switch_page("pages/2_Explore.py")

st.markdown("<br>", unsafe_allow_html=True)

# ── Stats Bar ───────────────────────────────────────────────────
st.markdown(render_gradient_divider(), unsafe_allow_html=True)

stat_cols = st.columns(4)

stats = [
    ("10+", "Destinations", "Curated collection"),
    ("AI", "Powered", "Google Gemini"),
    ("24/7", "Available", "Plan anytime"),
    ("100%", "Free", "No hidden costs"),
]

for col, (value, label, sub) in zip(stat_cols, stats):
    with col:
        st.metric(label=label, value=value, help=sub)

st.markdown("<br><br>", unsafe_allow_html=True)

# ── Getting Started CTA ────────────────────────────────────────
st.markdown(
    """
    <div style="text-align: center; padding: 2rem 0;">
        <h3 style="font-family: 'Outfit', sans-serif; font-weight: 700; font-size: 1.5rem; margin-bottom: 0.5rem;">
            Ready to plan your next adventure?
        </h3>
        <p style="color: #94a3b8; margin-bottom: 1.5rem;">
            Set your Gemini API key in the sidebar and start exploring!
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    if st.button("🚀 Start Planning", use_container_width=True, key="cta_btn"):
        st.switch_page("pages/1_Trip_Planner.py")
