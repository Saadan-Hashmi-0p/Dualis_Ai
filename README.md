Dualis AI 🤖🧠

Dualis AI is a Streamlit-based chatbot powered by Hugging Face models. It features two modes for versatile interactions:

General Mode: Open-ended conversations for casual queries

Focused Mode: Concise, precise answers on specific topics

The UI is clean, responsive, and includes chat history and a “typing…” animation for a natural feel. Future updates will include OCR, PDF processing, text-to-speech, and speech-to-text functionality.

Features

Two distinct chat modes: General & Focused

Clean and responsive UI with custom CSS

Separate chat histories for each mode

Typing animation for realism

Easy to extend with additional features

Tech Stack

Python

Streamlit

Hugging Face API

PIL (for logo handling)

Requests library

Setup & Usage

Clone the repository:

git clone [REPO_URL]
cd dualis-ai


Install dependencies:

pip install -r requirements.txt


Add your Hugging Face API token to secrets.toml:

[huggingface]
api_token = "YOUR_API_KEY_HERE"


Run the app:

streamlit run app.py

Notes

Make sure to use your own Hugging Face API key.

Currently in development; new features will be added.

License

MIT License
