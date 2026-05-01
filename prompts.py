def zero_shot_prompt(text):
    return [
        {"role": "system", "content": "You are an expert summarizer."},
        {"role": "user", "content": f"""
Summarize the following text.

Provide:
1. Short summary
2. Bullet points
3. Key insights

Text:
{text}
"""}
    ]


def few_shot_prompt(text):
    return [
        {"role": "system", "content": "You are an expert summarizer."},

        # Example
        {"role": "user", "content": "Text: AI is changing the world."},
        {"role": "assistant", "content": """
Summary: AI is transforming industries.

Bullet Points:
- Automates tasks
- Improves efficiency

Key Insights:
- AI adoption is increasing
"""},

        # Actual input
        {"role": "user", "content": f"""
Text:
{text}

Now generate summary, bullet points, and key insights.
"""}
    ]