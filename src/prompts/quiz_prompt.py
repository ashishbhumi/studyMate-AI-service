"""Quiz prompt template (placeholder)."""


def build_quiz_prompt(content: str, count: int = 5) -> str:
    """
    Build a prompt for generating quiz questions.
    
    Args:
        content: The content to generate quiz from
        count: Number of questions to generate
    
    Returns:
        The formatted prompt string
    """
    return f"""You are an expert teacher.

Generate quiz questions from the following content.

Rules:
- Return ONLY valid JSON.
- No markdown.
- No explanation.
- Generate exactly {count} questions.
- Each question must have:
    question
    options (4 choices)
    correct_answer

JSON Format:
{{
  "quiz":[
    {{
      "question":"",
      "options":["A", "B", "C", "D"],
      "correct_answer":"A"
    }}
  ]
}}

Content:
{content}"""
