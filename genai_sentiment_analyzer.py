
import ollama
import json

review = input("Enter customer review: ")

response = ollama.chat(
    model="llama3.2:1b",
    format="json",
    messages=[
        {
            "role": "system",
            
            "content": """
             You are an accurate customer review analyst.

             Analyze ONLY the information explicitly mentioned in the review.

                Rules:
                1. If the review contains both positive and negative feedback, sentiment MUST be Mixed.
                2. If it contains only positive feedback, sentiment MUST be Positive.
                3. If it contains only negative feedback, sentiment MUST be Negative.
                4. If there is no clear opinion, sentiment MUST be Neutral.
                5. Every positive statement explicitly mentioned in the review must be included in strengths.
                6. Every negative statement explicitly mentioned in the review must be included in weaknesses.
                7. Never invent strengths, weaknesses, or customer experiences.
                8. If no positive statements exist, return an empty strengths list.
                9. If no negative statements exist, return an empty weaknesses list.
               10. Suggestions must relate to actual weaknesses mentioned in the review.

                 Return valid JSON with these fields:
                 {
                   "sentiment": "",
                   "summary": "",
                   "strengths": [],
                   "weaknesses": [],
                   "suggestions": []
        }
"""
        },
        {
            "role": "user",
            "content": review
        }
    ]
)

result = json.loads(response["message"]["content"])
# Validate positive feedback
if "excellent" in review.lower():
    if "Excellent product" not in result["strengths"]:
        result["strengths"].append("Excellent product")

# Validate sentiment using Python

positive_words = ["excellent", "good", "amazing", "great", "wonderful", "love"]
negative_words = ["bad", "poor", "late", "terrible", "worst", "disappointed"]

positive_count = sum(
    1 for word in positive_words if word in review.lower()
)

negative_count = sum(
    1 for word in negative_words if word in review.lower()
)

if positive_count > 0 and negative_count > 0:
    result["sentiment"] = "Mixed"
elif positive_count > 0:
    result["sentiment"] = "Positive"
elif negative_count > 0:
    result["sentiment"] = "Negative"
else:
    result["sentiment"] = "Neutral"


print("\nCustomer Review Analysis:")
print(json.dumps(result, indent=4))
