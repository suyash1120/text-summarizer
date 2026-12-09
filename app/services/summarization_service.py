from app.infrastructure.groq_client import GroqClient

class SummarizationService:
    def __init__(self):
        self.llm = GroqClient()

    def summarize(self, text:str):
        prompt = f"""
        You are an expert text summarization assistant.
        Your task is to summarize the given text.
        Instructions:
        1. Preserve the original meaning.
        2. Extract the most important information.
        3. Remove unnecessary details.
        4. Use clear and simple language.
        5. Do not introduce information not present in the text.
        Text to summarize:
        {text}
        Provide a concise summary.
        """
        
        summary = self.llm.generate_response(
            prompt=prompt,
            model="qwen/qwen3.8-27b"
        )

        return summary