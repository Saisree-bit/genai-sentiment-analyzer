
import json

# Define sentiment keywords
positive_words = [
    "good", "excellent", "amazing", "great",
    "happy", "love", "wonderful"
]

negative_words = [
    "bad", "poor", "late", "terrible",
    "disappointed", "worst", "slow"
]

# Get customer review
review = input("Enter customer review: ").lower()

# Count positive and negative words
positive_count = sum(1 for word in positive_words if word in review)
negative_count = sum(1 for word in negative_words if word in review)

# Identify sentiment
if positive_count > 0 and negative_count > 0:
    sentiment = "Mixed"
elif positive_count > 0:
    sentiment = "Positive"
elif negative_count > 0:
    sentiment = "Negative"
else:
    sentiment = "Neutral"

# Generate a simple summary
if sentiment == "Positive":
    summary = "The customer expresses satisfaction with the product or service. The review contains positive feedback."
elif sentiment == "Negative":
    summary = "The customer expresses dissatisfaction with the product or service. The review contains negative feedback."
elif sentiment == "Mixed":
    summary = "The customer expresses both satisfaction and dissatisfaction. The review contains positive and negative feedback."
else:
    summary = "The customer does not express a clear positive or negative opinion. The review is neutral."

# Create JSON output
result = {
    "review": review,
    "sentiment": sentiment,
    "summary": summary
}

print("\nAnalysis Result:")
print(json.dumps(result, indent=4))
