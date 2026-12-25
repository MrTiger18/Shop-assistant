# Shop Assistant

A terminal chatbot that answers customer questions from a text file, using a local AI model with Ollama.

## Features
- Answers from notes.txt
- Says "I don't know" for topics not in the notes
- Easy to update: just edit the text file
- Runs on your own computer

## How to use
1. Install Ollama from ollama.com
2. Run: ollama pull llama3.2:3b
3. Run: python -m pip install ollama
4. Run: python ask_notes.py

## Limitations
It uses a small model, so answers can be wrong. Test before real use.

## What I learned
Reading files, prompt engineering, and testing AI answers.
