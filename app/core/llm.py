from transformers import pipeline

class LocalLLM:
    def __init__(self):
        # Lightweight QA model
        self.qa_pipeline = pipeline(
            "question-answering",
            model="distilbert-base-cased-distilled-squad"
        )

    def answer(self, question: str, context: str) -> str:
        if not context.strip():
            return "Answer not found in the provided documents."

        result = self.qa_pipeline(
            question=question,
            context=context
        )
        return result.get("answer", "Answer not found in the provided documents.")
