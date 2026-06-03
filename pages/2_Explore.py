"""
WanderAI - Destination Explorer Page
"""

import streamlit as st
from utils.helpers import inject_custom_css, render_card, render_gradient_divider, format_currency, render_sidebar
from utils.data import DESTINATIONS, ALL_REGIONS, ALL_TAGS, filter_destinations, search_destinations
from utils.gemini_client import GeminiClient

# Page configuration
st.set_page_config(
    page_title="Explore — WanderAI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Check query parameters to auto-select destination and redirect
if "dest" in st.query_params:
    dest_id = st.query_params["dest"]
    del st.query_params["dest"]
    
    from utils.data import get_destination_by_id
    selected_dest = get_destination_by_id(dest_id)
    if selected_dest:
        st.session_state["active_destination"] = selected_dest
        st.switch_page("pages/Destination_Detail.py")

# Custom styling
inject_custom_css()

# ── Sidebar ─────────────────────────────────────────────────────
render_sidebar()

def draw_3d_globe(destinations, target_lat=20, target_lng=15, target_altitude=2.3):
    import json
    import streamlit.components.v1 as components
    
    globe_data = []
    for d in destinations:
        if "coords" in d:
            globe_data.append({
                "id": d["id"],
                "name": d["name"],
                "country": d["country"],
                "emoji": d["emoji"],
                "lat": d["coords"]["lat"],
                "lng": d["coords"]["lng"],
                "color": "#06b6d4"
            })
            
    globe_data_json = json.dumps(globe_data)
    
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            body {{
                margin: 0;
                background-color: #0a0e1a;
                overflow: hidden;
            }}
            #globeViz {{
                width: 100vw;
                height: 480px;
            }}
            .globe-marker {{
                cursor: pointer;
                display: flex;
                flex-direction: column;
                align-items: center;
                filter: drop-shadow(0 0 8px rgba(6, 182, 212, 0.6));
                transition: transform 0.2s ease-in-out;
                position: relative;
            }}
            /* pulsating beacon ring under pins, Google Earth style */
            .globe-marker::before {{
                content: '';
                position: absolute;
                bottom: 24px;
                width: 14px;
                height: 14px;
                border-radius: 50%;
                background: rgba(6, 182, 212, 0.8);
                box-shadow: 0 0 10px #06b6d4;
                animation: pulse 1.6s infinite ease-out;
                z-index: -1;
            }}
            @keyframes pulse {{
                0% {{ transform: scale(0.6); opacity: 1; }}
                100% {{ transform: scale(2.8); opacity: 0; }}
            }}
            .globe-marker:hover {{
                transform: scale(1.25);
                filter: drop-shadow(0 0 15px rgba(139, 92, 246, 0.8));
            }}
            .globe-emoji {{
                font-size: 2.2rem;
                z-index: 2;
            }}
            .globe-label {{
                background: rgba(10, 14, 26, 0.85);
                color: #f1f5f9;
                font-family: 'Outfit', -apple-system, sans-serif;
                font-size: 0.72rem;
                font-weight: 700;
                padding: 3px 8px;
                border-radius: 20px;
                border: 1px solid rgba(6, 182, 212, 0.35);
                white-space: nowrap;
                margin-top: 4px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.6);
                pointer-events: none;
                z-index: 2;
            }}
            .globe-marker:hover .globe-label {{
                border-color: #8b5cf6;
                color: #22d3ee;
            }}
        </style>
        <script src="//unpkg.com/globe.gl"></script>
    </head>
    <body>
        <div id="globeViz"></div>
        <script>
            const markerData = {globe_data_json};
            const targetLat = {target_lat};
            const targetLng = {target_lng};
            const targetAlt = {target_altitude};
            
            const globe = Globe()
                (document.getElementById('globeViz'))
                .globeImageUrl('//unpkg.com/three-globe/example/img/earth-day.jpg')
                .bumpImageUrl('//unpkg.com/three-globe/example/img/earth-topology.png')
                .backgroundImageUrl('//unpkg.com/three-globe/example/img/night-sky.png')
                .atmosphereColor('#a5f3fc')
                .atmospherePowerOf(6.0)
                .htmlElementsData(markerData)
                .htmlElement(d => {{
                    const el = document.createElement('div');
                    el.className = 'globe-marker';
                    el.innerHTML = `
                        <span class="globe-emoji">${{d.emoji}}</span>
                        <span class="globe-label">${{d.name}}</span>
                    `;
                    el.onclick = () => {{
                        window.parent.location.href = window.parent.location.origin + '/Destination_Detail?dest=' + d.id;
                    }};
                    return el;
                }});
                
            globe.controls().autoRotate = (targetLat === 20 && targetLng === 15);
            globe.controls().autoRotateSpeed = 0.45;
            globe.controls().enableZoom = true;
            
            // Set wider start view for the flight zoom transition
            globe.pointOfView({{ lat: 20, lng: 15, altitude: 2.8 }}, 0);
            
            setTimeout(() => {{
                globe.pointOfView({{ lat: targetLat, lng: targetLng, altitude: targetAlt }}, 2200);
            }}, 200);
        </script>
    </body>
    </html>
    """
    components.html(html_code, height=480)

# --- EXPLORER GRID AND GLOBE VIEW ---
st.markdown(
    """
    <h1 style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 2.5rem; margin-bottom: 0.5rem;">
        🏛️ Destination Explorer
    </h1>
    <p style="color: #94a3b8; font-size: 1.1rem; margin-bottom: 1rem;">
        Discover featured destinations and unlock deeper AI-powered cultural and travel insights.
    </p>
    """,
    unsafe_allow_html=True,
)

with st.expander("🌍 Interactive 3D World Globe (Click pins to explore!)", expanded=True):
    # Setup coordinates list for fly locations
    globe_locations = {"🗺️ Full World View": (20, 15, 2.3)}
    for d in DESTINATIONS:
        if "coords" in d:
            globe_locations[f"{d['emoji']} {d['name']} ({d['country']})"] = (d["coords"]["lat"], d["coords"]["lng"], 0.95)
            
    selected_focus = st.selectbox(
        "🎯 Focus Globe / Fly to Destination:",
        options=list(globe_locations.keys()),
        index=0,
        help="Select a city to rotate and fly the camera smoothly down to its location, Google Earth-style!"
    )
    
    t_lat, t_lng, t_alt = globe_locations[selected_focus]
    draw_3d_globe(DESTINATIONS, target_lat=t_lat, target_lng=t_lng, target_altitude=t_alt)

# Search & Filters
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    search_q = st.text_input("🔍 Search", placeholder="Search by name, country, or keyword...", label_visibility="collapsed")
with col2:
    selected_region = st.selectbox("Region", ["All"] + list(ALL_REGIONS), label_visibility="collapsed")
with col3:
    selected_tags = st.multiselect("Tags/Vibe", list(ALL_TAGS), placeholder="Filter by vibe...", label_visibility="collapsed")

# Apply filters
if search_q:
    results = search_destinations(search_q)
    if selected_region != "All":
        results = [r for r in results if r["region"] == selected_region]
    if selected_tags:
        results = [r for r in results if any(tag in r["tags"] for tag in selected_tags)]
else:
    results = filter_destinations(tags=selected_tags, region=selected_region)

# Display grid
if not results:
    if search_q:
        st.markdown("### 🔍 Custom Destination Found")
        st.info(f"'{search_q}' is not in our pre-loaded featured destinations list, but you can explore it via AI!")
        
        if st.button(f"✨ Explore '{search_q}' via AI", use_container_width=True):
            has_key = bool(st.session_state.get("api_key"))
            with st.spinner(f"Creating profile for {search_q}..."):
                try:
                    if has_key:
                        client = GeminiClient(
                            api_key=st.session_state["api_key"],
                            model_name=st.session_state.get("model_name", "gemini-2.0-flash")
                        )
                        dest_data = client.generate_destination_data(search_q)
                        dest_data["id"] = search_q.lower().replace(" ", "_")
                    else:
                        from utils.helpers import generate_mock_destination
                        dest_data = generate_mock_destination(search_q)
                    
                    st.session_state["active_destination"] = dest_data
                    st.switch_page("pages/Destination_Detail.py")
                except Exception as e:
                    error_msg = str(e)
                    if "429" in error_msg or "quota" in error_msg.lower():
                        st.error("🚨 **API Quota Exceeded (Error 429)**")
                    else:
                        st.error(f"Failed to generate profile for '{search_q}': {error_msg}")
    else:
        st.warning("No destinations found matching your filters. Try clearing them!")
else:
    for row_start in range(0, len(results), 3):
        cols = st.columns(3)
        for i, col in enumerate(cols):
            idx = row_start + i
            if idx < len(results):
                dest = results[idx]
                with col:
                    st.markdown(
                        render_card(
                            title=f"{dest['emoji']} {dest['name']}",
                            subtitle=dest["country"],
                            description=dest["description"],
                            tags=dest["tags"],
                            budget=format_currency(dest["avg_budget"]["budget"]),
                        ),
                        unsafe_allow_html=True,
                    )
                    if st.button(f"👁️ Explore {dest['name']}", key=f"exp_{dest['id']}", use_container_width=True):
                        st.session_state["active_destination"] = dest
                        st.switch_page("pages/Destination_Detail.py")
