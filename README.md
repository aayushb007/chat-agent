# LangChain + Gemini env setup

This repository demonstrates a minimal setup to store and load API keys for Gemini and LangChain using environment variables.

Steps

1. Copy `.env.example` to `.env` and fill in your API keys:

   cp .env.example .env
   # then edit .env

2. Install dependencies (recommended to use a virtualenv):

   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

3. Run the small bootstrap to confirm keys are loaded:

   python main.py

Notes

- Never commit your `.env` file to git. Add `.env` to `.gitignore`.
- The example uses `python-dotenv` to load environment variables from `.env` during local development.
