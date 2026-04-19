from utils.ai_test_generator import generate_test_cases

def test_generate_login_cases():
    result = generate_test_cases("login page")

    print(result)  # to see output

    assert "test" in result.lower()