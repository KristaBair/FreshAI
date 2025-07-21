from AI_Agent.freshai import generate_recipes

def main():
    # Call the recipe generator with your inputs
    recipes = generate_recipes(
        num_people=4,
        ingredients="chicken, rice, broccoli",
        dietary="gluten-free"
    )

    # Output results to the console
    print(f"\nGenerated {len(recipes)} recipes:\n")

    for i, recipe in enumerate(recipes, 1):
        print(f"Recipe {i}: {recipe['title']}")
        print("Ingredients:")
        for ing in recipe['ingredients']:
            print(f"- {ing}")
        print("Instructions:")
        for step_num, step in enumerate(recipe['instructions'], 1):
            print(f"  {step_num}. {step}")
        print("=" * 40)

if __name__ == "__main__":
    main()
