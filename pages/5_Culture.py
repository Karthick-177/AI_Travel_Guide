"""
WanderAI - Cultural Guide Page
"""

import streamlit as st
from utils.helpers import inject_custom_css, render_gradient_divider, render_sidebar
from utils.gemini_client import GeminiClient

# Page configuration
st.set_page_config(
    page_title="Culture Guide — WanderAI",
    page_icon="🌐",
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
        🌐 Cultural Guide
    </h1>
    <p style="color: #94a3b8; font-size: 1.1rem; margin-bottom: 2rem;">
        Understand local customs, language essentials, and etiquette for any country.
    </p>
    """,
    unsafe_allow_html=True,
)

# Search input
default_val = st.session_state.pop("culture_query", "")
destination = st.text_input("🌍 Enter Destination / Country", value=default_val, placeholder="e.g., Japan, Morocco, Italy...")

has_key = bool(st.session_state.get("api_key"))

# Demo fallback data for Japan
DEMO_CULTURE = """## 🇯🇵 Japan Cultural Guide

### 🗣️ Essential Phrases
* **Konnichiwa** (kon-nee-chee-wah) — Hello
* **Arigatou gozaimasu** (ah-ree-gah-toh goh-zai-mas) — Thank you very much
* **Sumimasen** (soo-mee-mah-sen) — Excuse me / Sorry
* **Kore wa ikura desu ka?** (koh-reh wah ee-koo-rah des kah) — How much is this?
* **O-kaikei o onegai shimasu** (oh-kai-kei oh oh-neh-gai shee-mas) — The bill, please

### 🤝 Do's & Don'ts
* ✅ **Do**: Bow slightly when greeting others.
* ✅ **Do**: Take off your shoes when entering homes, temples, and traditional lodgings.
* ✅ **Do**: Stand on the designated side of escalators to let others walk past.
* ❌ **Don't**: Leave a tip. Tipping is not customary in Japan and can be considered insulting.
* ❌ **Don't**: Eat or drink while walking on the street. It is considered bad manners.
* ❌ **Don't**: Speak loudly on public transit or talk on your mobile phone.

### 💰 Tipping Customs
Tipping is strictly avoided. If you leave extra coins at a restaurant, the server will likely run down the street to return them to you. Instead, show appreciation by bowing and saying "Gochisousama deshita" (Thank you for the feast).
"""

if st.button("✨ Fetch Cultural Etiquette & Phrases", use_container_width=True):
    if not destination:
        st.error("Please enter a destination.")
    else:
        if has_key:
            with st.spinner(f"Gemini AI is analyzing customs and dialects of {destination}..."):
                try:
                    client = GeminiClient(
                        api_key=st.session_state["api_key"],
                        model_name=st.session_state.get("model_name", "gemini-2.0-flash")
                    )
                    culture_report = client.get_cultural_info(destination)
                    
                    st.markdown(render_gradient_divider(), unsafe_allow_html=True)
                    st.markdown(culture_report)
                except Exception as e:
                    error_msg = str(e)
                    if "429" in error_msg or "quota" in error_msg.lower():
                        st.error("🚨 **API Quota Exceeded (Error 429)**\n\nYour Gemini API key has exceeded its rate limits or daily quota.\n\n**How to fix:**\n1. Try switching the Gemini Model in the sidebar settings (e.g., from *Gemini 2.0 Flash* to *Gemini 1.5 Flash* or *Gemini 1.5 Pro*).\n2. Wait a moment and retry.\n3. Verify your API key has active billing or quota allocations in Google AI Studio.")
                    else:
                        st.error(f"Error fetching cultural information: {error_msg}")
        else:
            st.info(f"💡 Showing simulated guide for {destination} (Demo Mode). Set API key to fetch live custom guides.")
            st.markdown(render_gradient_divider(), unsafe_allow_html=True)
            from utils.helpers import generate_mock_culture
            st.markdown(generate_mock_culture(destination))
elif destination:
    # If pre-filled by a redirect or entered, auto-display mock guide if in Demo Mode and API key is missing
    if not has_key:
        st.markdown(render_gradient_divider(), unsafe_allow_html=True)
        from utils.helpers import generate_mock_culture
        st.markdown(generate_mock_culture(destination))
