"""
WanderAI - Budget Estimator Page
"""

import streamlit as st
import plotly.express as px
from utils.helpers import inject_custom_css, render_gradient_divider, format_currency, render_sidebar
from utils.gemini_client import GeminiClient

# Page configuration
st.set_page_config(
    page_title="Budget Estimator — WanderAI",
    page_icon="💰",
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
        💰 Budget Estimator
    </h1>
    <p style="color: #94a3b8; font-size: 1.1rem; margin-bottom: 2rem;">
        Get an AI-estimated cost breakdown for your next adventure.
    </p>
    """,
    unsafe_allow_html=True,
)

# Inputs
col1, col2 = st.columns([1, 1])

with col1:
    destination = st.text_input("📍 Destination", placeholder="e.g., Iceland, Cape Town, Kyoto...")
    duration = st.slider("📅 Duration (Days)", min_value=1, max_value=30, value=7)
    
with col2:
    travel_style = st.selectbox("🎒 Travel Style", ["Budget / Backpacker", "Mid-Range", "Luxury / Splurge"])
    travelers = st.number_input("👥 Number of Travelers", min_value=1, max_value=10, value=1)

has_key = bool(st.session_state.get("api_key"))

# Demo fallback data for visual styling
DEMO_BUDGET = """## 💰 Estimated Budget: $1,450 USD

### Category Breakdown:
- ✈️ Flights: $450
- 🏨 Accommodation: $500 ($100 per night × 5 nights)
- 🍽️ Food & Dining: $250 ($50 per day × 5 days)
- 🚇 Local Transport: $80
- 🎭 Activities & Attractions: $120
- 🛒 Shopping & Misc: $50

### Money-Saving Tips:
1. Buy a JR Pass before arriving in Japan for unlimited rail transit.
2. Eat at convenience stores like 7-Eleven or Lawson for breakfast; the quality is incredibly high!
3. Visit shrines and temples early in the morning to avoid crowd entry fees.
"""

if st.button("✨ Calculate Estimated Budget", use_container_width=True):
    if not destination:
        st.error("Please enter a destination.")
    else:
        if has_key:
            with st.spinner("Analyzing average travel costs & flight records..."):
                try:
                    client = GeminiClient(
                        api_key=st.session_state["api_key"],
                        model_name=st.session_state.get("model_name", "gemini-2.0-flash")
                    )
                    budget_report = client.estimate_budget(destination, duration, travel_style, travelers)
                    
                    st.markdown(render_gradient_divider(), unsafe_allow_html=True)
                    st.markdown("### 📊 AI Budget Analysis")
                    st.markdown(budget_report)
                    
                    # Try to parse data for a quick visualization chart if standard formats exist
                    # Simple heuristic parsing:
                    categories = ["Flights", "Accommodation", "Food & Dining", "Local Transport", "Activities & Attractions", "Shopping & Misc"]
                    values = []
                    for cat in categories:
                        # Find occurrences in response
                        found = False
                        for line in budget_report.split("\n"):
                            if cat.lower() in line.lower() and "$" in line:
                                try:
                                    # Extract number
                                    parts = line.split("$")
                                    num_str = "".join(c for c in parts[1].split()[0] if c.isdigit())
                                    values.append(float(num_str))
                                    found = True
                                    break
                                except:
                                    pass
                        if not found:
                            values.append(0)
                            
                    if sum(values) > 0:
                        st.markdown("#### Cost Allocation Chart")
                        fig = px.pie(
                            names=categories,
                            values=values,
                            hole=0.4,
                            color_discrete_sequence=px.colors.sequential.Cyan_r
                        )
                        fig.update_layout(
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(0,0,0,0)",
                            font_color="#f1f5f9",
                        )
                        st.plotly_chart(fig, use_container_width=True)
                        
                except Exception as e:
                    error_msg = str(e)
                    if "429" in error_msg or "quota" in error_msg.lower():
                        st.error("🚨 **API Quota Exceeded (Error 429)**\n\nYour Gemini API key has exceeded its rate limits or daily quota.\n\n**How to fix:**\n1. Try switching the Gemini Model in the sidebar settings (e.g., from *Gemini 2.0 Flash* to *Gemini 1.5 Flash* or *Gemini 1.5 Pro*).\n2. Wait a moment and retry.\n3. Verify your API key has active billing or quota allocations in Google AI Studio.")
                    else:
                        st.error(f"Error calculating budget: {error_msg}")
        else:
            st.info(f"💡 Showing simulated response for {destination} (Demo Mode). Set API key to analyze custom live data.")
            st.markdown(render_gradient_divider(), unsafe_allow_html=True)
            from utils.helpers import generate_mock_budget
            mock_budget = generate_mock_budget(destination, duration, travel_style, travelers)
            st.markdown(mock_budget)
            
            # Draw sample chart dynamically based on mock budget
            categories = ["Flights", "Accommodation", "Food & Dining", "Local Transport", "Activities & Attractions", "Shopping & Misc"]
            
            is_india = any(k in destination.lower() for k in ["india", "kerala", "goa", "delhi", "mumbai", "jaipur", "rajasthan", "agra"])
            if travel_style == "Budget / Backpacker":
                vals = [200, 15*duration*travelers, 8*duration*travelers, 5*duration*travelers, 6*duration*travelers, 4*duration*travelers] if is_india else [600, 35*duration*travelers, 20*duration*travelers, 10*duration*travelers, 15*duration*travelers, 10*duration*travelers]
            elif travel_style == "Mid-Range":
                vals = [350, 45*duration*travelers, 20*duration*travelers, 15*duration*travelers, 15*duration*travelers, 10*duration*travelers] if is_india else [900, 90*duration*travelers, 45*duration*travelers, 25*duration*travelers, 35*duration*travelers, 25*duration*travelers]
            else: # Luxury
                vals = [700, 120*duration*travelers, 50*duration*travelers, 40*duration*travelers, 35*duration*travelers, 30*duration*travelers] if is_india else [1800, 250*duration*travelers, 110*duration*travelers, 75*duration*travelers, 80*duration*travelers, 60*duration*travelers]
            
            fig = px.pie(
                names=categories,
                values=vals,
                hole=0.4,
                color_discrete_sequence=px.colors.sequential.Cyan_r
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#f1f5f9",
            )
            st.plotly_chart(fig, use_container_width=True)
