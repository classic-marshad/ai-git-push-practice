def clean_prompt(prompt: str) -> str:
    """Remove unnecessary whitespace from a prompt."""
    return " ".join(prompt.split())

def generate_response(prompt: str) -> str:
    """Simulate an LLM response."""
    return f"AI Response: {prompt}"


def main():
    user_prompt = "What is Retrieval-Augmented Generation?"
    response = generate_response(user_prompt)
    print(response)


if __name__ == "__main__":
    main()

