"""Small bootstrap to load environment variables for Gemini and LangChain keys.

Instructions:
 - Copy `.env.example` to `.env` and fill in your keys.
 - Install dependencies from `requirements.txt`.
"""

import os
from dotenv import load_dotenv


def load_keys():
	# Look for a .env file in the project root
	load_dotenv()

	gemini_key = os.getenv("GEMINI_API_KEY")
	langchain_key = os.getenv("LANGCHAIN_API_KEY")

	return gemini_key, langchain_key


def main():
	gemini_key, langchain_key = load_keys()

	if not gemini_key:
		print("GEMINI_API_KEY is not set. Copy .env.example to .env and add your key.")
	else:
		print("GEMINI_API_KEY loaded (length={}).".format(len(gemini_key)))

	if not langchain_key:
		print("LANGCHAIN_API_KEY is not set. Copy .env.example to .env and add your key.")
	else:
		print("LANGCHAIN_API_KEY loaded (length={}).".format(len(langchain_key)))


if __name__ == "__main__":
	main()
