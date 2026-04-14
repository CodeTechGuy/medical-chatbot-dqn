# import google.generativeai as genai

# # 🔥 Hardcoded API Key (for demo only)
# genai.configure(api_key="AIzaSyBz3dEiKLa0jgCIgIWE7h6226ImUZ4tKSc")

# model = genai.GenerativeModel("gemini-pro")


# def generate_medical_response(user_input, detected, next_questions, reason, predictions, history):
    
#     history_text = ""
    
#     for msg in history[-5:]:  # last 5 messages
#         history_text += f"{msg['role']}: {msg['content']}\n"

#     prompt = f"""
#     You are a professional medical assistant.

#     Conversation history:
#     {history_text}

#     Current user input: {user_input}

#     Detected symptoms: {detected}

#     Possible conditions: {predictions}

#     Suggested questions: {next_questions}

#     Reason: {reason}

#     Instructions:
#     - Be conversational
#     - Use context from history
#     - Ask smart follow-up questions
#     - Do NOT give final diagnosis
#     - Keep response natural
#     """

#     try:
#         response = model.generate_content(prompt)
#         return response.text
#     except Exception as e:
#         print("Gemini Error:", e)
#         return "⚠️ I'm having trouble processing your request right now. Please try again."
    







import os
from google import genai

# Create client
client = genai.Client(api_key=os.getenv("AIzaSyBz3dEiKLa0jgCIgIWE7h6226ImUZ4tKSc"))

def generate_response(user_input, results):
    diseases = ", ".join([r["disease"] for r in results])

    prompt = f"""
    You are a professional doctor AI.

    User symptoms: {user_input}
    Possible diseases: {diseases}

    Explain clearly, give precautions, and be conversational.
    Keep response short.
    """

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("Gemini error:", e)
        return "⚠️ AI response unavailable"