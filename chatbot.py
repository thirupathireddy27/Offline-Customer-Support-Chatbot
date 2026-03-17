import requests
import json
import os
import time

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# Adapted queries from technical (Ubuntu) to e-commerce content
QUERIES = [
    "How do I track my order?",
    "My discount code isn't working at checkout.",
    "Can I return an item I bought on sale?",
    "How do I change my shipping address after placing an order?",
    "Do you ship internationally?",
    "My payment was declined, what should I do?",
    "I received the wrong item in my package.",
    "When will my size be restocked?",
    "How do I cancel my order?",
    "What is the warranty on electronics?",
    "Can I use two promo codes on one order?",
    "Where is my refund? It's been 5 days.",
    "The item I received is damaged.",
    "Do you offer price matching?",
    "How can I delete my store account?",
    "Is it safe to save my credit card on your site?",
    "Can I do an exchange instead of a return?",
    "I forgot my account password.",
    "Do you have a physical store I can visit?",
    "How do I apply for your rewards program?"
]

def load_template(filename):
    filepath = os.path.join("prompts", filename)
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status() 
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def main():
    print("Starting chatbot evaluation...")
    zero_shot_template = load_template("zero_shot_template.txt")
    one_shot_template = load_template("one_shot_template.txt")
    
    os.makedirs("eval", exist_ok=True)
    results_file = os.path.join("eval", "results.md")
    
    # Initialize the markdown table in results.md
    with open(results_file, "w", encoding="utf-8") as f:
        f.write("# Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---|---|---|---|---|---|---|\n")
    
    for i, query in enumerate(QUERIES, 1):
        print(f"Processing query {i}/{len(QUERIES)}: {query}")
        
        # Zero-shot evaluation
        zero_shot_prompt = zero_shot_template.format(query=query)
        print("  Running Zero-Shot...")
        zero_shot_response = query_ollama(zero_shot_prompt)

        # One-shot evaluation
        one_shot_prompt = one_shot_template.format(query=query)
        print("  Running One-Shot...")
        one_shot_response = query_ollama(one_shot_prompt)

        with open(results_file, "a", encoding="utf-8") as f:
            # Escape newlines and pipes in response to keep markdown table intact
            zs_clean = zero_shot_response.replace('\n', ' <br> ').replace('|', '&#124;')
            f.write(f"| {i} | \"{query}\" | Zero-Shot | {zs_clean} | | | |\n")
            
            os_clean = one_shot_response.replace('\n', ' <br> ').replace('|', '&#124;')
            f.write(f"| {i} | \"{query}\" | One-Shot | {os_clean} | | | |\n")
            
        # Optional: slight delay to avoid overwhelming the local server 
        time.sleep(1)

    print(f"\nEvaluation complete! Results written to {results_file}")

if __name__ == "__main__":
    main()
