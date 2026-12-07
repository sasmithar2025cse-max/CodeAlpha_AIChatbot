# SmartBot – AI Chatbot

## Project Overview
SmartBot is an AI-powered chatbot developed using Python and Flask. It allows users to ask questions and receive intelligent responses through a locally running AI model using Ollama.

## Features
- AI-powered conversations
- Simple and user-friendly interface
- Real-time chatbot responses
- Conversation history during the session
- Dark and light themes
- Quick prompt suggestions
- Clear chat option
- Responsive design

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- Ollama
- Llama 3.2 (3B)

## Project Structure
```text
Task4-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

## Installation and Setup

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Install Ollama
Download Ollama from:
https://ollama.com/

### 3. Download the AI model
```bash
ollama pull llama3.2:3b
```

### 4. Run the application
```bash
python app.py
```

### 5. Open in your browser
```text
http://127.0.0.1:5000/
```

## How It Works
1. The user enters a question in the chatbot interface.
2. Flask receives the message.
3. The message is sent to the locally running Ollama model.
4. The AI model generates a response.
5. The response is displayed in the chatbot interface.

## Project Purpose
This project demonstrates the integration of a locally hosted AI language model with a Python Flask web application to build an interactive chatbot.

## Author
CodeAlpha Cloud Computing Internship – Task 4