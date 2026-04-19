import requests

def generate_test_cases(feature):
    url = "http://localhost:11434/api/generate"

    prompt = f"""
    Generate test cases for {feature}.
    Include:
    - Positive cases
    - Negative cases
    - Edge cases
    """

    response = requests.post(url, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })

    return response.json()["response"]