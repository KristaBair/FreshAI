import openai
import os
import json
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY_V2")

def generate_recipes(
    num_people: int,
    ingredients: str,
    dietary: str
) -> list[dict]:
    """
    Generate 3–5 recipes using OpenAI.

    Args:
        num_people (int): Number of people.
        ingredients (str): Ingredients to use.
        dietary (str): Dietary restrictions.

    Returns:
        List of recipes as dicts with 'title', 'ingredients', 'instructions'.
    """
    prompt = f"""
You are a professional chef. Create between 3 and 5 unique recipes for {num_people} people using these ingredients: {ingredients}.
Ensure they adhere to these dietary restrictions: {dietary}.
Return your answer as a JSON array where each item is an object with these keys:
"title" (string), 
"ingredients" (list of strings), 
"instructions" (list of step-by-step instructions).
Only output valid JSON. Do not include any extra text.
"""

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )

    content = response.choices[0].message.content.strip()

    try:
        recipes = json.loads(content)
    except json.JSONDecodeError:
        print("Failed to parse GPT response. Raw output below:")
        print(content)
        raise

    return recipes

if __name__ == "__main__":
    # Example usage when run directly
    recipes = generate_recipes(
        num_people=4,
        ingredients="chicken, rice, broccoli",
        dietary="gluten-free"
    )

    for i, recipe in enumerate(recipes, 1):
        print(f"\nRecipe {i}: {recipe['title']}")
        print("Ingredients:", ", ".join(recipe['ingredients']))
        print("Instructions:")
        for step in recipe['instructions']:
            print("-", step)
