from utils.ai_validator import validate_response

def fake_chatbot(prompt):
    # Simulated chatbot response
    responses = {
        "hello": "Hi! How can I help you?",
        "sad": "I'm sorry to hear that. I'm here for you.",
        "angry": "Take a deep breath. Let's calm down."
    }
    return responses.get(prompt, "I don't understand.")

def test_chatbot_response():
    prompt = "sad"
    response = fake_chatbot(prompt)

    assert validate_response(prompt, response) == True