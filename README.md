# 🌍 WanderAI — AI-Powered Travel Guide

WanderAI is a premium, feature-rich travel guide web application built using **Python**, **Streamlit**, and **Google Gemini/Groq APIs**. It features a modern, custom glassmorphism dark theme, an interactive 3D Globe with flight transitions, and a dedicated high-fidelity details showcase.

🚀 **Live Demo:** [Open App on Streamlit Cloud](https://share.streamlit.io/) *(Paste your deployed Streamlit URL here!)*

---

## ✨ Features

### 🌍 1. Interactive 3D World Globe (Google Earth-style)
- **Day-Satellite Imagery**: Immersive satellite day views of the Earth combined with high-resolution topographic relief layers.
- **Flight Transitions**: Choose a city from the dropdown selector and watch the globe smoothly rotate and fly from space down to that specific city (2.2s zoom).
- **Pulsating Beacons**: Energy pulse wave markers underneath location pins for enhanced visual feedback.

### 📸 2. Immersive 4K Showcase Carousel
- Replacing traditional grids, the details page features a high-definition slideshow carousel displaying crisp photography of city landmarks.
- Responsive next/prev controllers, dot indicator controls, frosted-glass caption overlays, and autoplay switches.

### 🤖 3. AI-Powered Trip Planner & Cultural Guides
- Interactive AI chat interface to build detailed day-by-day itineraries.
- Cost calculations by travel styles (Backpacker, Mid-Range, Luxury).
- Cultural quick-references for common local phrases, tipping customs, dress codes, and emergency details.
- Custom downloadable deep-dive AI travel reports.

---

## 🛠️ Technology Stack
- **Frontend / Server**: Streamlit (Python)
- **3D Graphics**: WebGL / Three.js, Globe.gl
- **APIs / Models**: Google Gemini (`gemini-2.0-flash`) and Groq AI (`llama-3.3-70b-versatile`)
- **Theme/Styling**: Custom CSS overrides (Glassmorphism, custom typography, gradient highlights)

---

## 💻 How to Run Locally

### 1. Clone the repository:
```bash
git clone https://github.com/Karthick-177/AI_Travel_Guide.git
cd AI_Travel_Guide
```

### 2. Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Run the application:
```bash
streamlit run app.py
```

### 4. Provide your API Key:
Open the application in your browser and enter your **Google Gemini** or **Groq AI** API Key in the sidebar settings panel. You can also run the app in **Demo Mode** with fully functional mock databases.

---

## 👤 Owner / Developer
- **Karthick** ([@Karthick-177](https://github.com/Karthick-177))

