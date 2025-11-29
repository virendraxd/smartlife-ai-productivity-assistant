from google.adk.agents import Agent

# -----------------------------
# Tool 1: Make Notes
# -----------------------------
def make_notes(text: str) -> dict:
    """
    Creates concise notes from the given text.
    """
    if not text.strip():
        return {"status": "error", "error_message": "No text provided."}
    
    # Simple placeholder logic: take first 150 characters
    notes = text[:150] + "..." if len(text) > 150 else text
    return {"status": "success", "notes": notes}


# -----------------------------
# Tool 2: Make MCQs
# -----------------------------
def make_mcq(text: str) -> dict:
    """
    Generates sample multiple-choice questions from the text.
    """
    if not text.strip():
        return {"status": "error", "error_message": "No text provided."}
    
    # Placeholder: generate two dummy questions
    questions = [
        {"question": "Q1: What is the main topic?", "options": ["Option A", "Option B", "Option C"], "answer": "Option A"},
        {"question": "Q2: List one key point from the text.", "options": ["Option A", "Option B", "Option C"], "answer": "Option B"},
    ]
    return {"status": "success", "mcqs": questions}


# -----------------------------
# Study Agent
# -----------------------------
study_agent = Agent(
    name="study_agent",
    model="gemini-2.5-flash-lite",
    description="Study assistant that can create concise notes and generate MCQs.",
    instruction="Answer study-related queries politely and concisely.",
    tools=[make_notes, make_mcq],
)
