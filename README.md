AI ChatBot – README
Overview

AI ChatBot is a simple conversational assistant built using Python Flask and the Ollama LLM framework.
The chatbot runs completely offline on your local machine using the Gemma2:9B model for generating responses.
Users can chat with the bot through a clean web interface.

This project is created for internship/project demonstration purposes to showcase integration of local LLMs with a web UI.

Features

Natural text-based conversation through a simple UI

Runs locally without internet

Uses the Gemma2 model via Ollama

Fast response with minimal system requirements

Flask-powered backend and AJAX-based frontend

Tech Stack

Backend: Python, Flask
Frontend: HTML, CSS, JavaScript
AI Model: Gemma2:9B (Ollama)
Environment: Runs fully offline

Project File Structure
AI ChatBot/
|── app.py
|── templates/
|     └── index.html
|── static/
|     ├── style.css
|     └── script.js

Installation & Setup
1. Install Ollama

Download and install from:
https://ollama.com/download

2. Pull the Gemma2 model
ollama pull gemma2:9b

3. Create a virtual environment
python -m venv venv

4. Activate environment

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate

5. Install dependencies
pip install flask requests

How to Run the Project

Start the Flask server:

python app.py


Then open in browser:

http://127.0.0.1:5000


You will see a chat interface where you can type and send messages.

How It Works (High Level)

User types a message in UI

Frontend sends request to Flask /chat

Flask sends text to Gemma2 model via requests.post() API call

Model returns generated response

UI displays bot response instantly

Example Chat
User: Hi
Bot: Hello! How can I assist you today?

Common Errors & Fixes

If no response or undefined appears:

Check if Ollama is running

Run ollama serve if needed

Check terminal for JSON errors

If UI button does not work:

Ensure script.js is correctly linked

Check browser console for errors

Future Improvements

Chat history saving

Voice input and output

Dark / light theme toggle