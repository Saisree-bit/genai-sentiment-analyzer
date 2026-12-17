# Gen AI Sentiment Analyzer

## Project Overview
A Generative AI-powered customer review analyzer that uses a locally running Large Language Model (LLM) to analyze customer feedback and generate structured JSON responses.

## Technologies Used
- Python
- Ollama
- Llama 3.2 (1B)
- JSON

## Features
- Accepts customer reviews as input.
- Analyzes customer sentiment.
- Classifies reviews as Positive, Negative, Mixed, or Neutral.
- Identifies customer strengths and weaknesses.
- Provides improvement suggestions.
- Generates structured JSON output.

## Prerequisites
- Python installed
- Ollama installed
- Llama 3.2 (1B) model downloaded
- Python Ollama package installed

## Installation

Install the required Python package:

```bash
pip install ollama
```

Download the model:

```bash
ollama pull llama3.2:1b
```

## How to Run

Start the Ollama server:

```bash
ollama serve
```

Keep the server running. Open another terminal and execute:

```bash
python genai_sentiment_analyzer.py
```

Enter a customer review when prompted.

## Example Input

```text
The product is excellent but delivery is late.
```

## Example Output

```json
{
    "sentiment": "Mixed",
    "summary": "The product is excellent but delivery is late.",
    "strengths": ["Excellent product"],
    "weaknesses": ["Delivery is late"],
    "suggestions": ["Improve delivery times."]
}
```

## Project Purpose
This project demonstrates how Python can interact with a locally running LLM to perform customer review analysis without requiring a paid AI API.


## Author

**Saisree**

GitHub: [@Saisree-bit](https://github.com/Saisree-bit)

This project was developed as part of my Generative AI learning journey.
