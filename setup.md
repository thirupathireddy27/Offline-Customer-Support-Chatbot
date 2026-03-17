# Environment Setup

These instructions walk through how to set up the Python environment and configure Ollama to run Meta's Llama 3.2 model entirely locally.

## 1. Install Ollama
You must install Ollama to run the models locally. 
- **Download**: [https://ollama.com/download](https://ollama.com/download)
- Install it per your operating system's standard installation process.

## 2. Pull the Llama 3.2 Model
Once Ollama is installed and running (check your system tray), open your terminal and download the required model weight (approx 2GB).
```bash
ollama pull llama3.2:3b
```
To test if it works interactively, run:
```bash
ollama run llama3.2:3b
```

## 3. Set Up the Python Environment
This project requires Python 3.8+.
```bash
# Create the virtual environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\activate
# OR (macOS/Linux)
# source venv/bin/activate

# Install the dependencies
pip install requests datasets
```

## 4. Run the Evaluation Script
With Ollama running in the background and your virtual environment activated, execute:
```bash
python chatbot.py
```
This will run the model against 20 e-commerce queries and generate the table inside `eval/results.md`.
