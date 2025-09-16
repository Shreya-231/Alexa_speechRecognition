import google.generativeai as genai

# Configure API key
genai.configure(api_key="AIzaSyAQ4TKwOr99W4Gu3f12IhaHuXzBYAMbGiQ")

# Initialize the model
model = genai.GenerativeModel("gemini-1.5-flash")  # or "gemini-pro"

# Send a prompt
response = model.generate_content("Explain how AI works in a few words")

# Print the response
print(response.text)
