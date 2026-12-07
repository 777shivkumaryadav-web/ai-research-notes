# ai-research-notes
# AI Research Notes

A Python tool that asks the Gemini API to explain any topic in simple words, saves each answer in an SQLite database, and shows all saved notes on an HTML/CSS page.

## Features
- Gets answers from the Gemini API
- Retries and switches to a backup model if the server is busy (503 error)
- Stores topics and answers in SQLite
- Builds a simple HTML page to view saved notes

## Files
- agent.py: asks Gemini and saves the answer
- makepage.py: builds results.html from the database

## How to run
1. Install Python and run: pip install google-genai
2. Get a free key from Google AI Studio
3. Set the key: set GEMINI_API_KEY=your_key
4. Run: python agent.py
