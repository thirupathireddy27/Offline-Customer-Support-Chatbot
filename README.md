# Offline Customer Support Chatbot

## Overview
This project evaluates the performance of the local Meta Llama 3.2 3B model for handling e-commerce customer support queries entirely offline. By doing this locally, all customer data acts under complete privacy, significantly reducing GDPR and API related costs. 

Using Ollama, this project serves 20 specialized queries adapted from the Ubuntu Dialogue dataset out to the 3B model to assess generated content for **Relevance**, **Coherence**, and **Helpfulness**, comparing both **Zero-Shot** and **One-Shot** prompt engineering techniques.

## Why Local LLMs?
- No API costs
- Absolute data privacy
- Guaranteed offline operation

## Project Methodology
1. Gather 20 IT support queries and convert them into E-commerce complaints or question formats.
2. Build two prompt architectures (Zero-shot vs One-shot).
3. Automate querying a local Ollama inference server using Python (`requests`).
4. Format output comparisons directly into markdown evaluating against three criteria (Relevance, Coherence, Helpfulness).

## Setup
Please see [setup.md](./setup.md) for full installation and system requirements.

## Directory Structure
- `chatbot.py`: Main execution script hitting the Ollama endpoint.
- `prompts/`: Contains `.txt` templates for zero-shot and one-shot evaluations.
- `eval/`: Contains `results.md` logging model outputs and analysis scores.
- `report.md`: Contains the written evaluation and analysis after running the experiment.
