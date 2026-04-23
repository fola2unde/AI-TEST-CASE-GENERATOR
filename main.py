import os
from openai import OpenAI
from fastapi import FastAPI

client = OpenAI()  # reads OPENAI_API_KEY from environment

def generate_test_cases(feature_description):
    prompt = f"""
    Generate detailed QA test cases for:
    {feature_description}

    Include:
    - Positive cases
    - Negative cases
    - Edge cases
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


def generate_playwright_tests(feature_description):
    prompt = f"""
    Generate Playwright test scripts (Python) for:
    {feature_description}

    Include:
    - Assertions
    - Page interactions
    """
    response = client.chat.completions.create(
        model="gpt-5.4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


app = FastAPI()

@app.get("/generate")
def generate(feature: str):
    return {
        "test_cases": generate_test_cases(feature),
        "playwright_code": generate_playwright_tests(feature)
    }


if __name__ == "__main__":
    feature = input("Enter feature: ")
    print(generate_test_cases(feature))