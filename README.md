# Einstein chat

A Gradio chat interface that uses Gemini to generate replies in the voice of Albert Einstein. The responses are fictional and should not be treated as historical quotations.

## How it works

[main.py](main.py) combines a character prompt, previous messages and the latest question using LangChain. Gradio displays the exchange and provides a control to clear the conversation.

## Local setup

Install Gradio, langchain-core, langchain-google-genai and python-dotenv. Set `GEMINI_API_KEY` in your shell, then run `python main.py`. Prompts are sent to Gemini. The configured model must be available to your account.
