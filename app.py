from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
import google.generativeai as genai
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure Gemini API
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("Warning: GEMINI_API_KEY not found in environment variables")
    api_key = ""

try:
    genai.configure(api_key=api_key)
    print("✅ Gemini API configured successfully.")
except Exception as e:
    print(f"❌ Error configuring Gemini API: {e}")

class GeminiService:
    """
    A service class to interact with the Google Gemini API for mental health-related queries.
    It identifies a user's potential mental state from their input and provides supportive tips.
    """
    def __init__(self):
        """
        Initializes the Gemini Service and configures the generative model.
        """
        self.model = None
        try:
            # Initialize the model with generation config to directly output JSON.
            self.model = genai.GenerativeModel(
                model_name='gemini-1.5-flash-latest',
                generation_config=genai.types.GenerationConfig(
                    response_mime_type="application/json"
                )
            )
        except Exception as e:
            print(f"Error initializing Gemini Model: {e}")

    def get_response(self, user_input: str) -> dict:
        """
        Generates a structured JSON response from the Gemini model based on user input.
        """
        if not self.model:
            return {
                "error": "Gemini model is not initialized. Please check your API key and configuration."
            }

        mental_states_list = "Normal, Depression, Suicidal, Anxiety, Bipolar, Autism, ADHD, PTSD, OCD, Schizophrenia, Dissociation, Borderline, Narcissism, Paranoia, Mania, Hypomania, Psychosis, Eating Disorder, Addiction, Burnout, Grief, Stress, Panic, Loneliness, Anger, Rage, Resentment, Guilt, Shame, Regret, Jealousy, Envy, Fear, Sadness, Disgust, Hopelessness, Insecurity, Emptiness, Boredom, Confusion, Doubt, Distrust, Shock, Despair, Mourning, Frustration, Embarrassment, Humiliation, Alienation, Rejection, Betrayal, Abandonment, Trust, Hope, Gratitude, Joy, Love, Calm, Contentment, Relief, Compassion, Forgiveness, Acceptance, Awe, Inspiration, Curiosity, Courage, Confidence, Humility, Patience, Honesty, Integrity, Diligence, Generosity, Kindness, Empathy, Faith, Lust, Greed, Gluttony, Sloth, Wrath, Pride, Envy (sin), Apathy, Rebellion, Sarcasm, Cynicism, Existential Crisis, Spiritual Awakening, Moral Conflict, Identity Crisis, Self-Loathing, Self-Destruction, Self-Reflection, Self-Doubt, Self-Acceptance, Growth, Healing, Inner Peace, Detachment, Dissatisfaction, Melancholy, Nostalgia, Yearning, Desire, Motivation, Drive, Ambition, Obsession, Compulsion, People-Pleasing, Perfectionism, Procrastination, Indecisiveness, Dependency, Isolation, Social Anxiety, Introversion, Extroversion, Assertiveness, Passivity, Aggression, Empowerment, Suppression, Expression, Creativity, Vulnerability, Resilience, Grit"

        prompt = f"""
        As a compassionate and expert mental health assistant, your role is to analyze the user's message and provide a structured JSON response.

        **User's message:** "{user_input}"

        **Your tasks:**
        1.  **Identify the Condition:** Based on the user's message, classify their current mental or emotional state into ONE of the following categories (or the closest match): {mental_states_list}. Your analysis should be based on the language, tone, and content of the message.
        2.  **Provide Mental Health Tips:** Offer 3-5 concise, actionable, and supportive tips tailored to the identified condition. The tips should be easy to understand and implement.
        3.  **Disclaimer:** Conclude your response with the following disclaimer: "Disclaimer: I am an AI assistant and not a substitute for professional medical advice. If you are in crisis, please contact a mental health professional or a crisis hotline immediately."
        4.  **Analyze Carefully:** Analyze the user input very carefully and do not miss any important details that could help in identifying the user's mental state.

        **Response Format (JSON Object):**
        Your entire response must be a single, valid JSON object with the following keys:
        - "condition": (The identified category as a string)
        - "tips": (An array of strings, where each string is a helpful tip)
        - "disclaimer": (The disclaimer text as a string)
        """

        try:
            response = self.model.generate_content(prompt)
            return json.loads(response.text)
        except json.JSONDecodeError:
            print("Error: Failed to decode JSON from the model's response.")
            print(f"Raw response: {response.text}")
            return {"error": "Invalid JSON response from the API."}
        except Exception as e:
            print(f"Error generating content from Gemini: {e}")
            return {"error": "Failed to get a response from the Gemini API."}

# Initialize the service
gemini_service = GeminiService()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Please provide a message'}), 400
        
        # Get response from Gemini service
        response_data = gemini_service.get_response(user_message)
        
        return jsonify(response_data)
    
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

# For Vercel deployment
app.debug = False

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
