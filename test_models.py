"""
Quick test script to verify ML models are working correctly
"""
import pickle
import re
import os

def clean_text(text):
    """Text cleaning function matching app.py"""
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#\w+", "", text)
    text = re.sub(r"[^A-Za-z\s]", "", text)
    return text.lower().strip()

def test_models():
    """Test the saved models with sample texts"""
    
    # Load model and vectorizer
    print("="*60)
    print("Loading Models...")
    print("="*60)
    
    try:
        with open("models/sentiment_model.pkl", "rb") as f:
            model = pickle.load(f)
        print("[OK] Model loaded successfully")
        
        with open("models/tfidf_vectorizer.pkl", "rb") as f:
            vectorizer = pickle.load(f)
        print("[OK] Vectorizer loaded successfully")
        
    except Exception as e:
        print(f"[ERROR] Error loading models: {e}")
        return
    
    # Test samples
    test_samples = [
        "I love this product! It's amazing!",
        "This is terrible. Worst experience ever.",
        "The weather is nice today.",
        "I hate waiting in long lines.",
        "Great service and friendly staff!",
        "Disappointed with the quality."
    ]
    
    print("\n" + "="*60)
    print("Testing Predictions")
    print("="*60)
    
    for text in test_samples:
        cleaned = clean_text(text)
        vectorized = vectorizer.transform([cleaned])
        prediction = model.predict(vectorized)[0]
        
        # Map prediction to sentiment
        if prediction in [2, 4]:
            sentiment = "Positive"
        else:
            sentiment = "Negative"
        
        print(f"\nText: {text}")
        print(f"Prediction: {prediction} -> {sentiment}")
    
    print("\n" + "="*60)
    print("[OK] All tests completed!")
    print("="*60)

if __name__ == "__main__":
    test_models()

