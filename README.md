# Interview Simulator Bot

A command-line technical interview simulator powered by Google Gemini.

## What it does
- Simulates a personalized technical interview based on a CV and target company
- The interviewer asks one question at a time and gives brief feedback after each answer
- Maintains full conversation context with automatic memory management

## Tech stack
- Python 3.12
- Google Gemini API (gemini-2.5-flash-lite)
- python-dotenv

## Setup
1. Clone the repository
2. Create a virtual environment: `python -m venv my_env`
3. Activate it: `.\my_env\Scripts\Activate.ps1`
4. Install dependencies: `pip install python-dotenv google-genai`
5. Create a `.env` file with: `GEMINI_API_KEY=your_key_here`
6. Run: `python interview_bot.py`

## Note
The `.env` file is excluded from the repository for security reasons.
To get an API key: https://aistudio.google.com/api-keys