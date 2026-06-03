"""
WanderAI - Destination Detail Page
A dedicated showcase page with high-definition slideshow carousels and AI-powered insights.
"""

import streamlit as st
from utils.helpers import inject_custom_css, render_sidebar, format_currency, render_gradient_divider
from utils.data import get_destination_by_id
from utils.gemini_client import GeminiClient

# Page configuration
st.set_page_config(
    page_title="Destination Guide — WanderAI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Parse query parameter if arriving from a globe link click
if "dest" in st.query_params:
    dest_id = st.query_params["dest"]
    # Remove from query params to keep URL clean
    del st.query_params["dest"]
    selected_dest = get_destination_by_id(dest_id)
    if selected_dest:
        st.session_state["active_destination"] = selected_dest

# Ensure we have an active destination in session state, fallback if not
if "active_destination" not in st.session_state:
    st.warning("No destination selected. Redirecting to Destination Explorer...")
    st.switch_page("pages/2_Explore.py")

dest = st.session_state["active_destination"]

# Injected custom styling
inject_custom_css()

# Render unified sidebar settings
render_sidebar()

# ── 4K Slideshow Component Builder ────────────────────────────────
def draw_4k_slideshow(dest_id, dest_name):
    import streamlit.components.v1 as components
    
    destination_photos = {
        "tokyo": {
            "names": ["Akihabara Town", "Meiji Shrine", "Tsukiji Fish Market", "TeamLab Digital Art", "Shibuya Crossing", "Tokyo Tower"],
            "ids": ["1504618223053-559bdef9dd5a", "1554797589-7241bb691973", "1493976040374-85c8e12f0c0e", "1524413840003-0586e5e027f3", "1503899036084-c55cdd92da26", "1540959733332-eab4deceeaf7"]
        },
        "paris": {
            "names": ["Eiffel Tower", "Louvre Museum", "Montmartre Hill", "Seine River", "Paris Cafes", "Versailles Palace"],
            "ids": ["1502602898657-3e91760cbb34", "1601887389937-0b02c26b6c3c", "1509840841025-9088ba78a826", "1549146474-72210b4841d9", "1499856871958-5b9627545d1a", "1520986606214-8b45d906fc41"]
        },
        "bali": {
            "names": ["Ubud Rice Terraces", "Uluwatu Cliffs", "Monkey Forest", "Seminyak Beach", "Mount Batur Peak", "Tirta Water Temple"],
            "ids": ["1537996194471-e657df975ab4", "1539367628448-4bc5c9d171c8", "1558005530-a7958876c20d", "1518005020951-eccb494ad742", "1577717900162-7b789c7ce052", "1537953773345-d172ccf13cf1"]
        },
        "new_york": {
            "names": ["Central Park East", "Statue of Liberty", "Times Square Crossroads", "Broadway Theatre", "Brooklyn Bridge Spans", "Manhattan Skyline"],
            "ids": ["1511216113906-8f57bb83e776", "1496442226666-8d4d0e62e6e9", "1534430480872-3498386e7856", "1532960401447-7dd05bef20b0", "1527269537047-40fbe503411a", "1485738422979-f5c462d49f74"]
        },
        "santorini": {
            "names": ["Blue Dome Church", "Oia Sunset Cliffs", "Village Streets", "Sea Caldera Views", "Santorini Coasts", "Whitewashed Villas"],
            "ids": ["1533105079780-92b9be482077", "1469854523086-cc02fe5d8800", "1516483638261-f4dbaf036963", "1515263487990-61b07816b324", "1501785888041-af3ef285b470", "1482862549707-f63cb32c5fd9"]
        },
        "marrakech": {
            "names": ["Jemaa el-Fnaa Souks", "Sahara Desert Dunes", "Bahia Palace Courtyard", "Medina Alleyways", "Atlas Mountains Pass", "Palm Oasis Groves"],
            "ids": ["1539650116574-8efeb43e2750", "1504280390367-361c6d9f38f4", "1585128719715-46776b56a0d1", "1539650116574-8efeb43e2750", "1548013147-3d5162481738", "1507525428034-b723cf961d3e"]
        },
        "iceland": {
            "names": ["Skogafoss Waterfall", "Northern Lights Aurora", "Blue Lagoon Geothermal", "Jokulsarlon Glacier Lagoon", "Reynisfjara Black Sands", "Kirkjufell Mountains"],
            "ids": ["1529963183134-61a90db47eaf", "1476514525535-07fb3b4ae5f1", "1504893524553-ac55fbb69dbe", "1489599849927-2ee91cede3ba", "1517411032315-54ef2cb783bb", "1528164344705-47542687000d"]
        },
        "cape_town": {
            "names": ["Table Mountain Spire", "Boulders Beach Penguins", "Cape Coastline Roads", "Bo-Kaap Houses", "Stellenbosch Vineyards", "Atlantic Ocean Waves"],
            "ids": ["1580618672591-eb180b1a973f", "1507608869274-d3177c8bb4c7", "1520116468818-03b29fcf802e", "1518156677180-95a2893f3e9f", "1551882547-ff40c63fe5fa", "1505852677746-ee2eff8a313e"]
        },
        "kyoto": {
            "names": ["Golden Pavilion Temple", "Bamboo Forest Path", "Fushimi Inari Torii", "Gion Traditional Quarter", "Zen Temple Garden", "Cherry Blossom Street"],
            "ids": ["1493976040374-85c8e12f0c0e", "1504618223053-559bdef9dd5a", "1542931287-023b9222b997", "1490730141103-dccd27d05034", "1528164344705-47542687000d", "1524413840003-0586e5e027f3"]
        },
        "dubai": {
            "names": ["Burj Khalifa Spire", "Burj Al Arab Hotel", "Desert Dune Safari", "Dubai Marina Yachts", "Palm Jumeirah Island", "Jumeirah Coastline Beaches"],
            "ids": ["1512453979798-5ea266f8880c", "1582672097784-2077f8636e3a", "1580674287408-57ab53c2672c", "1540959733332-eab4deceeaf7", "1618245341270-e4c6e6b8c8d8", "1506973035872-a4ec16b8e8d9"]
        }
    }
    
    default_photos = {
        "names": ["Scenic Views", "Local Highlights", "Historic Landmark", "Famous Sights", "Traditional Dining", "Wanderlust Adventure"],
        "ids": ["1469854523086-cc02fe5d8800", "1501785888041-af3ef285b470", "1476514525535-07fb3b4ae5f1", "1507525428034-b723cf961d3e", "1499856871958-5b9627545d1a", "1528164344705-47542687000d"]
    }
    
    photos = destination_photos.get(dest_id, default_photos)
    
    slides_list = []
    for name, img_id in zip(photos["names"], photos["ids"]):
        url = f"https://images.unsplash.com/photo-{img_id}?auto=format&fit=crop&w=1200&q=90"
        slides_list.append(f'{{name: "{name}", url: "{url}"}}')
    names_js_array = ",\n".join(slides_list)
    
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            body {{
                margin: 0;
                background-color: #0b0f19;
                font-family: 'Outfit', -apple-system, sans-serif;
                overflow: hidden;
            }}
            .carousel-container {{
                position: relative;
                width: 100%;
                height: 380px;
                border-radius: 16px;
                border: 1px solid rgba(255, 255, 255, 0.08);
                overflow: hidden;
                box-shadow: 0 8px 32px rgba(0,0,0,0.5);
            }}
            .slides-wrapper {{
                position: relative;
                width: 100%;
                height: 100%;
            }}
            .slide {{
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                opacity: 0;
                transition: opacity 0.8s cubic-bezier(0.4, 0, 0.2, 1);
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 1;
            }}
            .slide.active {{
                opacity: 1;
                z-index: 2;
            }}
            .slide img {{
                width: 100%;
                height: 100%;
                object-fit: cover;
            }}
            .caption-overlay {{
                position: absolute;
                bottom: 0;
                left: 0;
                right: 0;
                background: linear-gradient(to top, rgba(10,14,26,0.95) 0%, rgba(10,14,26,0.4) 60%, transparent 100%);
                padding: 35px 25px 20px;
                color: #f1f5f9;
                z-index: 3;
                pointer-events: none;
                transition: opacity 0.3s ease;
            }}
            .caption-title {{
                font-size: 1.25rem;
                font-weight: 800;
                letter-spacing: 0.02em;
                margin-bottom: 5px;
                background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                display: inline-block;
                text-transform: uppercase;
            }}
            .caption-subtitle {{
                font-size: 0.85rem;
                color: #cbd5e1;
                line-height: 1.4;
            }}
            .nav-btn {{
                position: absolute;
                top: 50%;
                transform: translateY(-50%);
                width: 40px;
                height: 40px;
                border-radius: 50%;
                background: rgba(17, 24, 39, 0.65);
                border: 1px solid rgba(255, 255, 255, 0.1);
                color: white;
                font-size: 1.1rem;
                cursor: pointer;
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 4;
                transition: all 0.3s ease;
                backdrop-filter: blur(8px);
            }}
            .nav-btn:hover {{
                background: rgba(6, 182, 212, 0.85);
                border-color: #06b6d4;
                transform: translateY(-50%) scale(1.08);
                box-shadow: 0 0 12px rgba(6,182,212,0.45);
            }}
            .nav-btn:active {{
                transform: translateY(-50%) scale(0.95);
            }}
            .prev-btn {{ left: 16px; }}
            .next-btn {{ right: 16px; }}
            
            .top-bar {{
                position: absolute;
                top: 16px;
                right: 16px;
                z-index: 4;
                display: flex;
                gap: 8px;
            }}
            .top-btn {{
                background: rgba(17, 24, 39, 0.65);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 20px;
                padding: 6px 14px;
                color: #cbd5e1;
                font-size: 0.7rem;
                font-weight: 700;
                cursor: pointer;
                display: flex;
                align-items: center;
                gap: 6px;
                text-transform: uppercase;
                letter-spacing: 0.05em;
                transition: all 0.3s ease;
                backdrop-filter: blur(8px);
            }}
            .top-btn:hover {{
                background: rgba(255, 255, 255, 0.15);
                border-color: rgba(255, 255, 255, 0.25);
                color: white;
            }}
            .top-btn.active {{
                background: rgba(6, 182, 212, 0.25);
                border-color: #06b6d4;
                color: #22d3ee;
            }}
            .badge-hd {{
                position: absolute;
                top: 16px;
                left: 16px;
                background: rgba(16, 185, 129, 0.2);
                border: 1px solid rgba(16, 185, 129, 0.4);
                color: #10b981;
                border-radius: 4px;
                padding: 4px 8px;
                font-size: 0.62rem;
                font-weight: 800;
                letter-spacing: 0.08em;
                z-index: 4;
                backdrop-filter: blur(8px);
            }}
            
            .thumbs-bar {{
                position: absolute;
                bottom: 12px;
                right: 20px;
                z-index: 4;
                display: flex;
                gap: 6px;
            }}
            .thumb-dot {{
                width: 9px;
                height: 9px;
                border-radius: 50%;
                background: rgba(255, 255, 255, 0.3);
                border: 1px solid rgba(0,0,0,0.25);
                cursor: pointer;
                transition: all 0.3s ease;
            }}
            .thumb-dot:hover {{
                background: rgba(255, 255, 255, 0.7);
            }}
            .thumb-dot.active {{
                background: #06b6d4;
                transform: scale(1.25);
                box-shadow: 0 0 8px #06b6d4;
            }}
        </style>
    </head>
    <body>
        <div class="carousel-container">
            <div class="badge-hd">📸 REAL 4K PHOTO SHOWCASE</div>
            <div class="top-bar">
                <button id="autoplay-btn" class="top-btn active">⏱️ Autoplay: ON</button>
            </div>
            
            <div class="slides-wrapper" id="slides-wrapper">
                <!-- Slides will be injected dynamically -->
            </div>
            
            <button class="nav-btn prev-btn" id="prev-btn">◀</button>
            <button class="nav-btn next-btn" id="next-btn">▶</button>
            
            <div class="caption-overlay">
                <div class="caption-title" id="caption-title">Caption Title</div>
                <div class="caption-subtitle" id="caption-subtitle">Real high-definition captured image.</div>
            </div>
            
            <div class="thumbs-bar" id="thumbs-bar">
                <!-- Dots will be injected dynamically -->
            </div>
        </div>
        
        <script>
            // Slide Data
            const slideData = [
                {names_js_array}
            ];
            
            const wrapper = document.getElementById('slides-wrapper');
            const thumbsBar = document.getElementById('thumbs-bar');
            
            slideData.forEach((slide, idx) => {{
                // Create slide
                const slideDiv = document.createElement('div');
                slideDiv.className = `slide ${{idx === 0 ? 'active' : ''}}`;
                slideDiv.innerHTML = `<img src="${{slide.url}}" alt="${{slide.name}}" loading="lazy">`;
                wrapper.appendChild(slideDiv);
                
                // Create dot
                const dot = document.createElement('div');
                dot.className = `thumb-dot ${{idx === 0 ? 'active' : ''}}`;
                dot.onclick = () => goToSlide(idx);
                thumbsBar.appendChild(dot);
            }});
            
            let currentIdx = 0;
            let autoplayInterval = null;
            let isAutoplay = true;
            
            const slides = document.querySelectorAll('.slide');
            const dots = document.querySelectorAll('.thumb-dot');
            const titleEl = document.getElementById('caption-title');
            const subtitleEl = document.getElementById('caption-subtitle');
            
            function updateSlideText() {{
                titleEl.style.opacity = 0;
                subtitleEl.style.opacity = 0;
                setTimeout(() => {{
                    titleEl.innerText = slideData[currentIdx].name.toUpperCase();
                    subtitleEl.innerText = "Real high-definition 4K photography of " + slideData[currentIdx].name + " in " + "{dest_name}" + ".";
                    titleEl.style.opacity = 1;
                    subtitleEl.style.opacity = 1;
                }}, 150);
            }}
            
            function showSlide(idx) {{
                slides[currentIdx].classList.remove('active');
                dots[currentIdx].classList.remove('active');
                
                currentIdx = (idx + slideData.length) % slideData.length;
                
                slides[currentIdx].classList.add('active');
                dots[currentIdx].classList.add('active');
                updateSlideText();
            }}
            
            function nextSlide() {{
                showSlide(currentIdx + 1);
            }}
            
            function prevSlide() {{
                showSlide(currentIdx - 1);
            }}
            
            function goToSlide(idx) {{
                showSlide(idx);
                if (isAutoplay) {{
                    resetAutoplay();
                }}
            }}
            
            function startAutoplay() {{
                autoplayInterval = setInterval(nextSlide, 4500);
            }}
            
            function stopAutoplay() {{
                clearInterval(autoplayInterval);
            }}
            
            function resetAutoplay() {{
                stopAutoplay();
                startAutoplay();
            }}
            
            document.getElementById('prev-btn').onclick = () => {{
                prevSlide();
                if (isAutoplay) resetAutoplay();
            }};
            document.getElementById('next-btn').onclick = () => {{
                nextSlide();
                if (isAutoplay) resetAutoplay();
            }};
            
            const autoplayBtn = document.getElementById('autoplay-btn');
            autoplayBtn.onclick = () => {{
                isAutoplay = !isAutoplay;
                if (isAutoplay) {{
                    autoplayBtn.innerText = "⏱️ Autoplay: ON";
                    autoplayBtn.classList.add('active');
                    startAutoplay();
                }} else {{
                    autoplayBtn.innerText = "⏱️ Autoplay: OFF";
                    autoplayBtn.classList.remove('active');
                    stopAutoplay();
                }}
            }};
            
            // Initial render
            updateSlideText();
            startAutoplay();
        </script>
    </body>
    </html>
    """
    components.html(html_code, height=380)

# ── Layout Rendering ────────────────────────────────────────────────

# 1. Back Button at Top
if st.button("← Back to Destination Explorer", use_container_width=True, key="back_top"):
    st.session_state.pop("active_destination", None)
    st.switch_page("pages/2_Explore.py")

# 2. Premium Hero Container
st.markdown(
    f"""
    <div style="background: linear-gradient(135deg, rgba(6, 182, 212, 0.15) 0%, rgba(139, 92, 246, 0.12) 50%, rgba(245, 158, 11, 0.04) 100%); 
                border: 1px solid rgba(255, 255, 255, 0.06); border-radius: 20px; padding: 2.2rem; margin: 1rem 0 2rem 0; 
                position: relative; overflow: hidden; backdrop-filter: blur(20px); text-align: center;">
        <span style="font-size: 3.8rem; display: block; margin-bottom: 0.5rem; filter: drop-shadow(0 4px 10px rgba(6, 182, 212, 0.35));">{dest['emoji']}</span>
        <h1 style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 3.2rem; margin: 0; 
                   background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 50%, #f59e0b 100%); 
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
                   letter-spacing: -0.01em;">{dest['name']}</h1>
        <p style="color: #06b6d4; font-size: 1.15rem; font-weight: 700; margin: 0.4rem 0 1.2rem 0; letter-spacing: 0.08em; text-transform: uppercase;">
            {dest['country']} • {dest['region']}
        </p>
        <p style="color: #cbd5e1; font-size: 1.05rem; max-width: 800px; margin: 0 auto; line-height: 1.7;">
            {dest['description']}
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 3. Two-Column Workspace Layout
col1, col2 = st.columns([5, 3])

with col1:
    # Upgraded 4K slideshow component in place of 3D cube
    st.markdown("### 📸 Immersive Highlights (Real HD Slideshow)")
    draw_4k_slideshow(dest["id"], dest["name"])
    
    st.markdown("### 🌟 Must-See Highlights")
    for hl in dest["highlights"]:
        st.markdown(
            f"""
            <div style="background: rgba(255, 255, 255, 0.02); border-left: 3px solid #06b6d4; 
                        padding: 0.8rem 1.2rem; margin-bottom: 0.6rem; border-radius: 0 10px 10px 0; 
                        font-size: 0.95rem; color: #cbd5e1; transition: background 0.3s ease;
                        border-top: 1px solid rgba(255, 255, 255, 0.01); border-right: 1px solid rgba(255, 255, 255, 0.01);">
                {hl}
            </div>
            """,
            unsafe_allow_html=True,
        )

with col2:
    # Budget Details Card
    st.markdown("### 💰 Average Daily Budget")
    st.markdown(
        f"""
        <div style="background: linear-gradient(145deg, rgba(17, 24, 39, 0.9), rgba(26, 32, 53, 0.7)); 
                    border: 1px solid rgba(255, 255, 255, 0.06); border-radius: 16px; padding: 1.8rem; 
                    margin-bottom: 1.8rem; box-shadow: var(--shadow); backdrop-filter: blur(12px);">
            <div style="font-family: 'Outfit', sans-serif; font-size: 0.85rem; color: #94a3b8; 
                       text-transform: uppercase; letter-spacing: 0.08em; text-align: center; margin-bottom: 1.2rem;">
                Estimated Daily Expenses
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.9rem 0; border-bottom: 1px solid rgba(255,255,255,0.05);">
                <span style="color: #cbd5e1; font-weight: 500;">🎒 Budget / Backpacker</span>
                <span style="color: #10b981; font-weight: 700; font-family: 'Outfit'; font-size: 1.2rem;">
                    {format_currency(dest['avg_budget']['budget'])}
                </span>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.9rem 0; border-bottom: 1px solid rgba(255,255,255,0.05);">
                <span style="color: #cbd5e1; font-weight: 500;">✈️ Mid-Range Traveler</span>
                <span style="color: #8b5cf6; font-weight: 700; font-family: 'Outfit'; font-size: 1.2rem;">
                    {format_currency(dest['avg_budget']['mid_range'])}
                </span>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 0.9rem 0 0.2rem 0;">
                <span style="color: #cbd5e1; font-weight: 500;">🥂 Luxury / Splurge</span>
                <span style="color: #f59e0b; font-weight: 700; font-family: 'Outfit'; font-size: 1.2rem;">
                    {format_currency(dest['avg_budget']['luxury'])}
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    # Travel Info Details Card
    st.markdown("### 🧭 Travel Essentials")
    st.markdown(
        f"""
        <div style="background: linear-gradient(145deg, rgba(17, 24, 39, 0.9), rgba(26, 32, 53, 0.7)); 
                    border: 1px solid rgba(255, 255, 255, 0.06); border-radius: 16px; padding: 1.5rem; 
                    margin-bottom: 1.8rem; box-shadow: var(--shadow); backdrop-filter: blur(12px);">
            <div style="margin-bottom: 0.9rem;">
                <span style="color: #94a3b8; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.05em; display:block; text-transform: uppercase;">🕒 Best Time To Visit</span>
                <span style="color: #f1f5f9; font-weight: 600; font-size: 1rem;">{dest['best_time']}</span>
            </div>
            <div style="margin-bottom: 0.9rem;">
                <span style="color: #94a3b8; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.05em; display:block; text-transform: uppercase;">💱 Local Currency</span>
                <span style="color: #f1f5f9; font-weight: 600; font-size: 1rem;">{dest['currency']}</span>
            </div>
            <div>
                <span style="color: #94a3b8; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.05em; display:block; text-transform: uppercase;">💬 Spoken Language</span>
                <span style="color: #f1f5f9; font-weight: 600; font-size: 1rem;">{dest['language']}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    # Page Action Redirections
    st.markdown("### ⚡ Quick Planner Actions")
    if st.button("✈️ Plan Trip in AI Planner", use_container_width=True, key="action_plan"):
        st.session_state["planner_query"] = f"Plan a trip to {dest['name']}, {dest['country']}."
        st.switch_page("pages/1_Trip_Planner.py")
        
    if st.button("🌐 Open Cultural Guide", use_container_width=True, key="action_culture"):
        st.session_state["culture_query"] = dest["name"]
        st.switch_page("pages/5_Culture.py")

# 4. Deeper AI Insights section
st.markdown(render_gradient_divider(), unsafe_allow_html=True)
st.markdown("### 🤖 Deeper AI Insights")

has_key = bool(st.session_state.get("api_key"))

if not has_key:
    st.warning("🔑 Set your API Key in the sidebar settings panel to generate a custom, deep-dive travel analysis report for this destination using AI.")
else:
    if st.button(f"✨ Generate AI Travel Report for {dest['name']}", key=f"ai_report_page_{dest['id']}", use_container_width=True):
        with st.spinner(f"Scanning AI databases for the latest tips, tricks, and itineraries for {dest['name']}..."):
            try:
                client = GeminiClient(
                    api_key=st.session_state["api_key"],
                    model_name=st.session_state.get("model_name", "gemini-2.0-flash")
                )
                report = client.explore_destination(f"{dest['name']}, {dest['country']}")
                
                st.markdown(
                    f"""
                    <div style="background: rgba(255, 255, 255, 0.02); border: 1px solid rgba(255, 255, 255, 0.06); 
                                border-radius: 12px; padding: 2rem; margin-top: 1.5rem;">
                        {report}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                
                # Provide download option
                st.download_button(
                    label=f"📥 Download {dest['name']} AI Report",
                    data=report,
                    file_name=f"{dest['name'].lower().replace(' ', '_')}_ai_report.md",
                    mime="text/markdown",
                    use_container_width=True
                )
            except Exception as e:
                error_msg = str(e)
                if "429" in error_msg or "quota" in error_msg.lower():
                    st.error("🚨 **API Quota Exceeded (Error 429)**\n\nYour API key has hit its limits.\n\n**How to fix:**\n1. Wait a few moments and try again.\n2. Switch to a different model/provider in the sidebar.\n3. Make sure your API billing is configured properly.")
                else:
                    st.error(f"Failed to generate report: {error_msg}")

st.markdown("<br><br>", unsafe_allow_html=True)

# 5. Back Button at Bottom
if st.button("✖ Close and Back to Explorer", use_container_width=True, key="back_bottom"):
    st.session_state.pop("active_destination", None)
    st.switch_page("pages/2_Explore.py")
