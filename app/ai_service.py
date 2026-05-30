from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_error(language, error, code):

    prompt = f"""
        You are an expert AI debugging assistant.

        Analyze ONLY the provided error and code.

        IMPORTANT RULES:
        - Do NOT create hypothetical examples
        - Do NOT assume missing code
        - Do NOT explain unrelated concepts
        - Keep the response concise and practical
        - Use simple developer-friendly language
        - Focus ONLY on solving the actual issue
        - Avoid long paragraphs
        - Keep answers short and structured

        Return response in this format only:

        ## Error
        Short explanation of the error.

        ## Root Cause
        Why the error happened.

        ## Fix
        Steps to solve the issue.

        ## Optimized Code
        Provide corrected and cleaner code only if applicable.

        ## Optimization Suggestions
        Mention only meaningful performance or memory improvements.

        Programming Language:
        {language}

        Error:
        {error}

        Code:
        {code}
        """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text