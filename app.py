import logging

from flask import Flask, render_template, request, jsonify

from fresh import generate_recipes

app = Flask(__name__)
logger = logging.getLogger(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}

    ingredients = (data.get("ingredients") or "").strip()
    dietary = (data.get("dietary") or "none").strip()

    try:
        num_people = int(data.get("num_people") or 1)
    except (TypeError, ValueError):
        num_people = 1

    if not ingredients:
        return jsonify({"error": "Please enter at least one ingredient."}), 400

    num_people = max(1, min(num_people, 20))

    try:
        recipes = generate_recipes(
            num_people=num_people,
            ingredients=ingredients,
            dietary=dietary or "none",
        )
    except Exception:  # noqa: BLE001
        logger.exception("Recipe generation failed")
        return jsonify({"error": "Could not generate recipes. Please try again."}), 502

    return jsonify({"recipes": recipes})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
