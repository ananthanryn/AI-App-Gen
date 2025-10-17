from openai import OpenAI
from typing import Tuple
from models import AppRequest
import os

os.environ["OPENAI_BASE_URL"] = "https://aipipe.org/openai/v1"
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
openai_client = OpenAI(api_key=OPENAI_API_KEY)


def generate_app_code(request: AppRequest) -> Tuple[str, str]:
    repo_name = request.task_name.replace(' ', '-').lower()
    if request.modification_prompt:
        prompt = f"""
        You are modifying an existing application named '{repo_name}'.
        The current functionality is: {request.functionality}.
        The requested modification is: '{request.modification_prompt}'.

        Generate the complete, single-file HTML/Tailwind/JavaScript code for the *modified* application.
        Your response must ONLY contain the raw HTML code block, starting with <html> and ending with </html>.
        Use Tailwind CSS for styling (load via CDN) and ensure the app is fully responsive and functional.
        """
        commit_message = f"Update: {request.modification_prompt[:50]}..."
    else:
        prompt = f"""
        Generate a complete, single-file HTML/Tailwind/JavaScript web application for the task: '{request.task_name}' with the functionality: '{request.functionality}'.
        Your response must ONLY contain the raw HTML code block, starting with <html> and ending with </html>.
        Use Tailwind CSS for styling (load via CDN) and ensure the app is fully responsive and functional.
        """
        commit_message = f"Initial commit: Created {request.task_name}"

    completion = openai_client.chat.completions.create(
        model="openai/gpt-4.1-nano",
        messages=[
            {"role": "system", "content": "You are a specialized AI designed to generate complete, single-file HTML/Tailwind/JavaScript web applications. Your response must *only* contain the raw HTML code, starting with `<html>` and ending with `</html>`. Use Tailwind CSS for styling (load via CDN) and ensure the app is fully responsive and functional. Do not include any external file links for CSS or JavaScript, except for the Tailwind CDN link. Do not include any explanation or markdown code block syntax."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    raw_code = completion.choices[0].message.content.strip()
    if raw_code.startswith('```'):
        raw_code = '\n'.join(raw_code.split('\n')[1:-1]).strip()

    return raw_code, commit_message
