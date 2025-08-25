# Import the necessary libraries
import vertexai
from vertexai.generative_models import GenerativeModel
from dotenv import load_dotenv # Import the load_dotenv function

#
# --- NEW CODE BLOCK ---
# Load the environment variables from the .env file
# This should be the VERY FIRST thing your script does.
#
load_dotenv()
#
# --- END NEW CODE BLOCK ---
#

# TODO: Replace 'your-project-id' with your actual project ID
PROJECT_ID = "genai-career-advisor"
LOCATION = "asia-south1"

# Initialize Vertex AI. It will now automatically find the credentials
# that were loaded from your .env file.
vertexai.init(project=PROJECT_ID, location=LOCATION)

# Load the Gemini 1.5 Pro model
model = GenerativeModel("gemini-1.5-pro")

# This is your prompt!
prompt = "Suggest one future-proof career for a student in India who has skills in Python and an interest in creative arts."

print(f"Asking the AI: {prompt}")

# Send the prompt to the model and get a response
response = model.generate_content(prompt)

# Print out the AI's answer
print("\n--- AI Response ---")
print(response.text)
print("--------------------")