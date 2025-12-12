import pickle
import os
import sys

def check_pickle_file(filepath):
    """Check if a pickle file exists and can be loaded."""
    print(f"\n{'='*60}")
    print(f"Checking: {filepath}")
    print('='*60)
    
    # Check if file exists
    if not os.path.exists(filepath):
        print(f"[X] File does not exist!")
        return False
    
    # Check file size
    size = os.path.getsize(filepath)
    print(f"[OK] File exists")
    print(f"[OK] File size: {size:,} bytes ({size/1024:.2f} KB)")
    
    # Try to load the pickle file
    try:
        with open(filepath, "rb") as f:
            obj = pickle.load(f)
        print(f"[OK] Pickle file can be loaded successfully")
        print(f"[OK] Object type: {type(obj).__name__}")
        
        # Try to get more info about the object
        if hasattr(obj, '__dict__'):
            print(f"[OK] Object has attributes")
        if hasattr(obj, 'shape'):
            print(f"[OK] Shape: {obj.shape}")
        if hasattr(obj, 'vocabulary_'):
            print(f"[OK] Vectorizer vocabulary size: {len(obj.vocabulary_)}")
        if hasattr(obj, 'classes_'):
            print(f"[OK] Model classes: {obj.classes_}")
            
        return True
    except Exception as e:
        print(f"[X] Error loading pickle file: {e}")
        return False

if __name__ == "__main__":
    files_to_check = [
        "models/sentiment_model.pkl",
        "models/tfidf_vectorizer.pkl"
    ]
    
    print("\n" + "="*60)
    print("PICKLE FILES CHECK")
    print("="*60)
    
    results = []
    for filepath in files_to_check:
        results.append(check_pickle_file(filepath))
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    if all(results):
        print("[OK] All pickle files are valid and can be loaded!")
    else:
        print("[X] Some pickle files have issues!")
        sys.exit(1)

