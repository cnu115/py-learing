from transformers import pipeline
from config import AI_MODEL_NAME

class AIService:
    def __init__(self):
        self.classifier = pipeline("sentiment-analysis", model=AI_MODEL_NAME)
    
    def analyze_sentiment(self, text: str):
        try:
            result = self.classifier(text[:512])
            return {
                "sentiment": result[0]["label"],
                "confidence": round(result[0]["score"], 2)
            }
        except Exception as e:
            return {"error": str(e)}
    
    def extract_keywords(self, text: str):
        words = text.lower().split()
        return list(set(w for w in words if len(w) > 3))[:5]

ai_service = AIService()
