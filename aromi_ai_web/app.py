from flask import Flask, render_template, request
import google.generativeai as genai

# -------------------------------
# CONFIGURE YOUR API KEY
# -------------------------------
genai.configure(api_key="YOUR_API_KEY_HERE")  # Replace with your Google AI API key

app = Flask(__name__)

# -------------------------------
# FALLBACK RESPONSE FUNCTION
# -------------------------------
def fallback_response(user_input):
    user_input = user_input.lower().strip()
    words = user_input.split()

    # --- Health topics ---
    if "stress" in words or "anxiety" in words or "depression" in words:
        return "Try deep breathing, meditation, short walks, and regular sleep to reduce stress."
    elif "sleep" in words or "insomnia" in words or "tired" in words:
        return "Maintain a consistent sleep schedule and avoid screens before bedtime."
    elif "diet" in words or "eat" in words or "nutrition" in words or "food" in words:
        return "Eat fresh fruits, vegetables, whole grains, and stay hydrated. Avoid junk food."
    elif "exercise" in words or "workout" in words or "fitness" in words or "activity" in words:
        return "Include at least 30 minutes of moderate exercise daily like walking, jogging, or yoga."
    elif "water" in words or "hydration" in words or "thirsty" in words:
        return "Drink at least 8 glasses of water daily to stay hydrated."
    elif "fever" in words or "cold" in words or "flu" in words:
        return "For mild fever or cold, rest well, drink fluids, and maintain hygiene. Consult a doctor if needed."
    elif "headache" in words or "migraine" in words:
        return "Rest in a dark room, stay hydrated, and avoid stress triggers. See a doctor if persistent."
    elif "diabetes" in words:
        return "Maintain a balanced diet, monitor blood sugar, and follow your doctor’s advice."
    elif "blood pressure" in words or "hypertension" in words:
        return "Monitor blood pressure, reduce salt intake, exercise, and consult your doctor if needed."
    elif "health" in words or "wellness" in words or "healthy" in words:
        return "Maintain a balanced lifestyle: diet, exercise, hydration, sleep, and stress management."

    # --- Greetings ---
    greetings = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]
    if any(word in words for word in greetings):
        return "Hello! I am AroMi AI, your health assistant. How can I help you today?"

    # --- Unrelated queries ---
    return "I am specialized in health and wellness guidance. I can help you with diet, exercise, sleep, stress, and common health issues."

# -------------------------------
# ROUTE: Landing Page
# -------------------------------
@app.route("/")
def home():
    return render_template("index.html")  # Landing page

# -------------------------------
# ROUTE: Chat Page
# -------------------------------
@app.route("/chat", methods=["GET", "POST"])
def chat():
    response = None  # No output before user submits
    if request.method == "POST":
        user_input = request.form.get("user_input", "")

        try:
            # Try AI API first
            model = genai.GenerativeModel("models/gemini-1.5-flash")
            ai_response = model.generate_content(
                f"You are AroMi AI, an adaptive health and wellness assistant. Answer simply: {user_input}"
            )
            response = ai_response.text

        except Exception as e:
            print("API Error:", e)
            # Use fallback if API fails
            response = fallback_response(user_input)

    return render_template("chat.html", response=response)

# -------------------------------
# RUN FLASK APP
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
    