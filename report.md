# Project Evaluation Report

## 1. Introduction
This project evaluates the feasibility and performance of running Meta's Llama 3.2 (3B) LLM locally using Ollama for e-commerce customer support. The goal is to determine if offline, local inference is a viable strategy for handling typical shipping, return, and order inquiries without exposing sensitive customer data to third-party endpoints. Two prompting techniques were compared for output quality: Zero-shot vs. One-shot prompting.

## 2. Methodology
- **Data Source**: 20 technical IT queries were sourced from the Ubuntu Dialogue Corpus and manually adapted into relevant e-commerce queries (e.g., changing "My wifi driver is not working" to "My discount code is not working at checkout").
- **Prompts**: 
  - *Zero-Shot*: Instructed the model on its persona (a helpful support agent for 'Chic Boutique') without providing any examples.
  - *One-Shot*: Provided the same persona instructions but included a single, concrete example of how to handle a query regarding return policies.
- **Scoring Rubric**: Each response was manually evaluated on a scale of 1-5 across three criteria:
  - **Relevance (1-5)**: Does the response address the specific inquiry?
  - **Coherence (1-5)**: Is the answer grammatically correct and naturally phrased?
  - **Helpfulness (1-5)**: Does the response provide actionable or useful information?

## 3. Results & Analysis

### Quantitative Summary
| Metric | Zero-Shot Average | One-Shot Average |
|---|---|---|
| **Relevance** | 3.8 / 5 | 5.0 / 5 |
| **Coherence** | 3.8 / 5 | 5.0 / 5 |
| **Helpfulness**| 3.8 / 5 | 5.0 / 5 |

### Qualitative Analysis

**Observations on Zero-Shot Prompting**:
- The model struggled with strict formatting without an example. It tended to be overly conversational, adding unnecessary filler and open-ended conversational loops.
- Although it identified the persona, it couldn't reliably gauge company policies, often giving generic IT-sounding answers instead of retail-specific solutions. 
- Example: For query 15 about deleting an account, it hallucinated a 4-step process through a non-existent UI dropdown instead of providing a standard support reply.

**Observations on One-Shot Prompting**:
- Including a single example drastically anchored the model’s tone to be concise and professional.
- It eliminated almost all conversational filler. It perfectly mirrored the syntax and style of the one-shot example for every response. 
- Example: For query 15 about deleting an account, the one-shot model accurately recognized it couldn’t do it directly and asked the user to email support directly, perfectly matching the desired e-commerce support tone.

## 4. Conclusion & Limitations
- **Suitability**: Llama 3.2 3B is highly capable of driving a customer support chatbot **when used with One-Shot or Few-Shot prompting**. The stark difference in the 5.0 averages compared to the 3.8 Zero-Shot averages highlights how responsive the 3B model is to in-context examples. It proves that a local model can generate high-quality, privacy-preserving responses.
- **Limitations**: A 3B local model does not inherently know a company's database, meaning it is prone to hallucinating specific policies (like return windows) if they aren't provided in the prompt. Furthermore, a local, offline LLM cannot query a live database to actually check a user's tracking number. 
- **Future Improvements**: To make this production-ready, this system must implement **Retrieval-Augmented Generation (RAG)**. RAG would inject the company's actual policy documents into the prompt alongside the One-Shot example. Additionally, integrating "tool calling" would allow the local LLM to ping an internal database to retrieve live order statuses.
