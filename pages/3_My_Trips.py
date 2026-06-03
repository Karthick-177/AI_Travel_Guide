"""
WanderAI - Saved Trips Page
"""

import streamlit as st
from utils.helpers import inject_custom_css, render_gradient_divider, render_card, render_sidebar

# Page configuration
st.set_page_config(
    page_title="My Trips — WanderAI",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom styling
inject_custom_css()

# ── Sidebar ─────────────────────────────────────────────────────
render_sidebar()

# Title
st.markdown(
    """
    <h1 style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 2.5rem; margin-bottom: 0.5rem;">
        📋 My Trips
    </h1>
    <p style="color: #94a3b8; font-size: 1.1rem; margin-bottom: 2rem;">
        Access and export your saved travel itineraries.
    </p>
    """,
    unsafe_allow_html=True,
)

# Initialize Session State
if "saved_trips" not in st.session_state:
    st.session_state["saved_trips"] = []

saved_trips = st.session_state["saved_trips"]

if not saved_trips:
    st.info("You haven't saved any trips yet! Use the **Trip Planner** page to chat with WanderAI and save your custom itineraries.")
    if st.button("✈️ Go to Trip Planner"):
        st.switch_page("pages/1_Trip_Planner.py")
else:
    # Sidebar listing of saved trips for quick switching
    st.markdown("### 🗺️ Saved Plans")
    
    # Active trip selection
    trip_titles = [trip["title"] for trip in saved_trips]
    selected_trip_title = st.selectbox("Select a Saved Trip to View", trip_titles)
    
    # Retrieve active trip
    active_trip = next(t for t in saved_trips if t["title"] == selected_trip_title)
    
    st.markdown(render_gradient_divider(), unsafe_allow_html=True)
    
    # Render active trip details
    st.markdown(f"## {active_trip['title']}")
    st.caption(f"Created on: {active_trip['created_at']}")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(active_trip["content"])
    
    with col2:
        st.markdown("### 🛠️ Actions")
        
        # Download
        st.download_button(
            "📥 Export as Markdown",
            data=active_trip["content"],
            file_name=f"{active_trip['title'].lower().replace(' ', '_')}_itinerary.md",
            mime="text/markdown",
            use_container_width=True
        )
        
        # Share (Copy to Clipboard / formatted print message)
        if st.button("🔗 Copy / Show Plain Text", use_container_width=True):
            st.text_area("Copy content below:", active_trip["content"], height=300)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Delete
        if st.button("🗑️ Delete Trip Plan", type="secondary", use_container_width=True):
            st.session_state["saved_trips"] = [t for t in saved_trips if t["id"] != active_trip["id"]]
            st.success(f"Trip '{active_trip['title']}' deleted successfully.")
            # Reset active view or refresh
            time_delay = 1
            st.rerun()
            
    # Quick itinerary analysis summary card
    st.markdown(render_gradient_divider(), unsafe_allow_html=True)
