"""
LLM generator using Gemini 2.5 Pro.

Responsibilities:
- Send grounded prompt to Gemini
- Return generated answer text only
"""

import os
import google.generativeai as genai


class Generator:
    def __init__(
        self,
        model_name: str = "gemini-2.5-flash",
        temperature: float = 0.2,
        max_output_tokens: int = 512,
    ) -> None:
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError(
                "GEMINI_API_KEY environment variable is not set"
            )

        genai.configure(api_key=api_key)

        self.model = genai.GenerativeModel(
            model_name=model_name,
            generation_config={
                "temperature": temperature,
                "max_output_tokens": max_output_tokens,
            },
        )

    def generate(self, prompt: str) -> str:
        """
        Generate an answer from a grounded prompt.
        """
        response = self.model.generate_content(prompt)

        if not response or not response.text:
            return "I don't know based on the provided document."

        return response.text.strip()