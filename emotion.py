# emotion.py

from transformers import pipeline

# Load pretrained emotion classifier
emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

def detect_emotion(text):
    results = emotion_classifier(text)[0]

    # Sort by highest probability
    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results  # returns all emotions with scores