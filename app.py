from flask import Flask, request, render_template
import pickle
import re
import os

app = Flask(__name__)

# -------------------
# Load Model & Vectorizer
# -------------------
MODEL_PATH = "models/sentiment_model.pkl"
VECTORIZER_PATH = "models/tfidf_vectorizer.pkl"

model = None
vectorizer = None

try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    with open(VECTORIZER_PATH, "rb") as f:
        vectorizer = pickle.load(f)

    print("✔ Model & Vectorizer Loaded Successfully!")

except Exception as e:
    print("❌ Error loading model/vectorizer:", e)


# -------------------
# Text Cleaning Function
# -------------------
def clean_text(text):
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#\w+", "", text)
    text = re.sub(r"[^A-Za-z\s]", "", text)
    return text.lower().strip()


# -------------------
# Home Page
# -------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------
# Predict Route (Positive & Negative Only)
# -------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Check if model and vectorizer are loaded
        if model is None or vectorizer is None:
            return render_template("index.html", prediction_text="⚠ Error: Model or vectorizer not loaded. Please check the model files.")

        text = request.form.get("message")

        if not text:
            return render_template("index.html", prediction_text="⚠ Please enter text")

        cleaned = clean_text(text)
        vectorized = vectorizer.transform([cleaned])

        prediction = model.predict(vectorized)[0]

        # -------------------
        # ONLY POSITIVE & NEGATIVE
        # Standard datasets: 0 = Negative, 4 = Positive
        # Your dataset: 0 or 1 = Negative, 2 or 4 = Positive
        # -------------------

        if prediction in [2, 4]:
            result = "Positive 😊"
        else:
            result = "Negative 😠"

        return render_template("index.html", prediction_text=f"Sentiment: {result}")

    except Exception as e:
        return render_template("index.html", prediction_text=f"Error: {e}")


# -------------------
# Run App
# -------------------
if __name__ == "__main__":
    app.run(debug=True)
