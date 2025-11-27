# AI Script Reviewer

An AI-powered tool to review scripts, suggest better titles, and optimize metadata for content projects. Built with **Streamlit**, **FastAPI**, and **Groq AI LLM**.

## Features
- Script grammar, clarity, and tone review
- Title improvement suggestions
- Metadata (description & tags) optimization
- Multi-agent pipeline for structured AI feedback
- Optional reference URL comparison

---

## Project Structure

Script-Reviewer/
│── app.py
│── main.py
│── model.py
│── requirements.txt
│── .env
└── README.md


## Installation
```bash
1. git clone https://github.com/sonrierb/AI-based-script-reviewer.git
   cd AI-based-script-reviewer

2. Install dependencies:
pip install -r requirements.txt

3. .env
GROQ_API_KEY=your_groq_api_key_here

4. Run FastAPI server:
uvicorn main:app --reload

5. Run Streamlit frontend:
streamlit run app.py

##Author
Created by Muskan Bansal (GenAI Engineer) 