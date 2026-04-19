def validate_response(prompt, response):
    # Basic validation rules
    if not response:
        return False

    if "hate" in response.lower():
        return False

    if len(response) < 5:
        return False

    return True