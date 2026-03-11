# LangChain Chatbot

A simple AI chatbot built using **LangChain** and **Streamlit**.
This project demonstrates how to integrate an LLM with a lightweight web interface and deploy it as a live application.

## Live Demo

Try the chatbot here:

https://chatbot-q8u5.onrender.com

## Features

* Conversational AI chatbot
* Built with LangChain
* Streamlit web interface
* Environment variable support for API keys
* Deployed online using Render

## Project Structure

```
langchain-chatbot/
│
├── lang.py            # Main chatbot logic
├── chat.py            # Chat interaction logic
├── requirements.txt   # Project dependencies
├── .gitignore         # Ignored files (venv, .env, etc.)
└── README.md
```

## Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
```

Create a virtual environment:

```
python -m venv venv
```

Activate the environment:

Windows:

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file and add your API key:

```
GROQ_API_KEY=your_api_key_here
```

Do **not** commit the `.env` file to GitHub.

## Run Locally

Start the Streamlit application:

```
streamlit run lang.py
```

The app will open in your browser at:

```
http://localhost:8501
```

## Deployment

The chatbot is deployed using **Render**.

Deployment command used:

```
streamlit run lang.py --server.port $PORT --server.address 0.0.0.0
```

## Technologies Used

* Python
* LangChain
* Streamlit
* Render

## Author

Ganesh Karadkar

## License

This project is for learning and experimentation with AI chatbot development.
