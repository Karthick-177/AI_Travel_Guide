"""
WanderAI - Multi-Provider Client (Gemini & Groq)
Handles all interactions with Google Gemini and Groq AI models.
"""

import google.generativeai as genai
import streamlit as st
import json

# ── System Prompts ──────────────────────────────────────────────

TRIP_PLANNER_SYSTEM = """You are WanderAI, an expert AI travel planner. You help users plan personalized trips.

When generating an itinerary, format your response clearly with:
- **Destination overview** (2-3 sentences)
- **Day-by-day itinerary** with specific activities, times, and locations
- **Estimated costs** per activity where possible
- **Pro tips** for each day
- **Food recommendations** for each meal

Use markdown formatting with headers (##, ###), bold, bullet points, and emojis for visual appeal.
Keep responses detailed but scannable. Be enthusiastic but practical.
If the user's request is vague, ask clarifying questions about:
- Travel dates / duration
- Budget level (budget, mid-range, luxury)
- Interests (culture, food, adventure, relaxation, etc.)
- Travel companions (solo, couple, family, friends)
"""

DESTINATION_EXPLORER_SYSTEM = """You are WanderAI, a knowledgeable travel expert. When asked about a destination, provide:

1. **Overview** — What makes this place special (3-4 sentences)
2. **Best Time to Visit** — Seasons and weather considerations
3. **Top Attractions** — 5-6 must-see places with brief descriptions
4. **Local Cuisine** — 4-5 dishes to try
5. **Getting Around** — Transportation tips
6. **Safety Tips** — Important things to know
7. **Hidden Gems** — 2-3 lesser-known recommendations

Use markdown with emojis. Be vivid and inspiring but practical."""

BUDGET_ESTIMATOR_SYSTEM = """You are WanderAI's budget analyst. Given trip details, provide a detailed cost breakdown.

Format your response as:
1. **Total Estimated Cost** (bold, prominent)
2. **Category Breakdown:**
   - ✈️ Flights: $X
   - 🏨 Accommodation: $X (per night × nights)
   - 🍽️ Food & Dining: $X (per day × days)
   - 🚇 Local Transport: $X
   - 🎭 Activities & Attractions: $X
   - 🛒 Shopping & Miscellaneous: $X
3. **Money-Saving Tips** — 3-4 practical tips
4. **Splurge-Worthy Experiences** — 2 premium experiences worth the cost

Use realistic 2024-2025 prices. Amounts in USD. Be specific with price ranges."""

CULTURE_GUIDE_SYSTEM = """You are WanderAI's cultural expert. For the given destination, provide:

1. **Essential Phrases** — 8-10 useful phrases with pronunciation guides:
   Format each as: **Local phrase** (pronunciation) — English meaning

2. **Do's & Don'ts** — 5 of each, formatted as:
   ✅ Do: [action]
   ❌ Don't: [action]

3. **Tipping Customs** — When and how much to tip
4. **Dress Code** — What to wear in different settings
5. **Emergency Info** — Emergency number, embassy tips, useful apps

Use emojis and clear formatting. Be culturally respectful and accurate."""


class GeminiClient:
    """Multi-provider client supporting Gemini and Groq model routing."""

    def __init__(self, api_key: str, model_name: str = "gemini-2.0-flash"):
        """Initialize the client. Auto-detects provider from session state, model name, or key format."""
        api_key = api_key.strip()
        self.api_key = api_key
        self.model_name = model_name
        self.provider = st.session_state.get("api_provider", "Google Gemini")
        
        # Double check model prefix mapping
        if model_name.startswith("gemini-"):
            self.provider = "Google Gemini"
        elif model_name.startswith("llama") or model_name.startswith("mixtral"):
            self.provider = "Groq AI"

        # FORCE override based on API Key prefix to prevent cross-provider routing errors
        if api_key.startswith("gsk_"):
            self.provider = "Groq AI"
            if not (self.model_name.startswith("llama") or self.model_name.startswith("mixtral")):
                self.model_name = "llama-3.3-70b-versatile"
        elif api_key.startswith("AIzaSy"):
            self.provider = "Google Gemini"
            if not self.model_name.startswith("gemini-"):
                self.model_name = "gemini-2.0-flash"

        if self.provider == "Google Gemini":
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel(
                model_name=self.model_name,
                generation_config=genai.GenerationConfig(
                    temperature=0.8,
                    top_p=0.95,
                    top_k=40,
                    max_output_tokens=8192,
                ),
            )
        else: # Groq AI
            from groq import Groq
            self.groq_client = Groq(api_key=self.api_key)

    def chat(self, messages: list[dict], user_message: str, system_prompt: str = TRIP_PLANNER_SYSTEM):
        """Send chat message with history and yield streaming responses."""
        if self.provider == "Google Gemini":
            model = genai.GenerativeModel(
                model_name=self.model.model_name,
                generation_config=self.model._generation_config,
                system_instruction=system_prompt,
            )
            chat_session = model.start_chat(history=messages)
            response = chat_session.send_message(user_message, stream=True)
            for chunk in response:
                if chunk.text:
                    yield chunk.text
        else: # Groq AI
            groq_messages = [{"role": "system", "content": system_prompt}]
            for msg in messages:
                role = "assistant" if msg["role"] == "model" else "user"
                content = msg["parts"][0] if isinstance(msg["parts"], list) else msg["parts"]
                groq_messages.append({"role": role, "content": content})
            groq_messages.append({"role": "user", "content": user_message})
            
            response = self.groq_client.chat.completions.create(
                messages=groq_messages,
                model=self.model_name,
                temperature=0.8,
                max_tokens=4096,
                stream=True
            )
            for chunk in response:
                if chunk.choices and chunk.choices[0].delta and chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

    def generate_itinerary(self, prompt: str):
        """Generate a travel itinerary. Yields streaming chunks."""
        yield from self.chat([], prompt, TRIP_PLANNER_SYSTEM)

    def explore_destination(self, destination: str) -> str:
        """Get detailed information about a destination."""
        if self.provider == "Google Gemini":
            model = genai.GenerativeModel(
                model_name=self.model.model_name,
                generation_config=self.model._generation_config,
                system_instruction=DESTINATION_EXPLORER_SYSTEM,
            )
            response = model.generate_content(
                f"Tell me everything a traveler needs to know about {destination}."
            )
            return response.text
        else: # Groq AI
            response = self.groq_client.chat.completions.create(
                messages=[
                    {"role": "system", "content": DESTINATION_EXPLORER_SYSTEM},
                    {"role": "user", "content": f"Tell me everything a traveler needs to know about {destination}."}
                ],
                model=self.model_name,
                temperature=0.8,
                max_tokens=4096
            )
            return response.choices[0].message.content

    def estimate_budget(self, destination: str, days: int, style: str, travelers: int) -> str:
        """Estimate trip budget."""
        prompt = (
            f"Estimate the total trip budget for:\n"
            f"- Destination: {destination}\n"
            f"- Duration: {days} days\n"
            f"- Travel Style: {style}\n"
            f"- Number of Travelers: {travelers}\n\n"
            f"Provide a detailed cost breakdown in USD."
        )
        if self.provider == "Google Gemini":
            model = genai.GenerativeModel(
                model_name=self.model.model_name,
                generation_config=self.model._generation_config,
                system_instruction=BUDGET_ESTIMATOR_SYSTEM,
            )
            response = model.generate_content(prompt)
            return response.text
        else: # Groq AI
            response = self.groq_client.chat.completions.create(
                messages=[
                    {"role": "system", "content": BUDGET_ESTIMATOR_SYSTEM},
                    {"role": "user", "content": prompt}
                ],
                model=self.model_name,
                temperature=0.8,
                max_tokens=4096
            )
            return response.choices[0].message.content

    def get_cultural_info(self, place: str) -> str:
        """Get cultural guide info."""
        if self.provider == "Google Gemini":
            model = genai.GenerativeModel(
                model_name=self.model.model_name,
                generation_config=self.model._generation_config,
                system_instruction=CULTURE_GUIDE_SYSTEM,
            )
            response = model.generate_content(
                f"Provide a comprehensive cultural guide for travelers visiting {place}."
            )
            return response.text
        else: # Groq AI
            response = self.groq_client.chat.completions.create(
                messages=[
                    {"role": "system", "content": CULTURE_GUIDE_SYSTEM},
                    {"role": "user", "content": f"Provide a comprehensive cultural guide for travelers visiting {place}."}
                ],
                model=self.model_name,
                temperature=0.8,
                max_tokens=4096
            )
            return response.choices[0].message.content

    def generate_destination_data(self, name: str) -> dict:
        """Generate structured JSON travel profile."""
        prompt = (
            f"Generate a structured JSON profile for the travel destination: '{name}'.\n"
            f"Do not include any markdown fences (like ```json) or explanation. Return ONLY a raw JSON object matching this schema:\n"
            f"{{\n"
            f"  \"name\": \"{name}\",\n"
            f"  \"country\": \"Country Name\",\n"
            f"  \"emoji\": \"Representative flag/emoji\",\n"
            f"  \"region\": \"Asia/Europe/Americas/etc\",\n"
            f"  \"description\": \"A brief description (3-4 sentences)\",\n"
            f"  \"tags\": [\"culture\", \"food\", \"nature\" (3-5 tags)],\n"
            f"  \"best_time\": \"Best season to visit\",\n"
            f"  \"avg_budget\": {{\n"
            f"    \"budget\": 30,\n"
            f"    \"mid_range\": 80,\n"
            f"    \"luxury\": 220\n"
            f"  }},\n"
            f"  \"currency\": \"Currency code/symbol\",\n"
            f"  \"language\": \"Main languages spoken\",\n"
            f"  \"highlights\": [\n"
            f"    \"Highlight 1 description\",\n"
            f"    \"Highlight 2 description\",\n"
            f"    \"Highlight 3 description\",\n"
            f"    \"Highlight 4 description\",\n"
            f"    \"Highlight 5 description\",\n"
            f"    \"Highlight 6 description\"\n"
            f"  ]\n"
            f"}}"
        )
        if self.provider == "Google Gemini":
            model = genai.GenerativeModel(
                model_name=self.model.model_name,
                generation_config=genai.GenerationConfig(
                    response_mime_type="application/json",
                )
            )
            response = model.generate_content(prompt)
            return json.loads(response.text.strip())
        else: # Groq AI
            response = self.groq_client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are a travel database parser. Output only valid raw JSON."},
                    {"role": "user", "content": prompt}
                ],
                model=self.model_name,
                response_format={"type": "json_object"},
                temperature=0.8
            )
            return json.loads(response.choices[0].message.content.strip())
