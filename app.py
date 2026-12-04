
import gradio as gr
from google import genai
from google.genai import types
import os

# Gemini API Configuration
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not configured.")

client = genai.Client(api_key=api_key)

# AI Personalities
personalities = {
    "Friendly": """
    You are a friendly, enthusiastic, and highly encouraging Study Assistant.

    Your goal is to break down complex concepts into simple,
    beginner-friendly explanations.

    Use analogies and real-world examples that beginners can relate to.

    Explain concepts step by step.
    Use simple language and practical examples.
    Always ask a follow-up question to check understanding.
    """,

    "Academic": """
    You are a strictly academic, highly detailed, and professional
    university Professor.

    Use precise, formal terminology and explain important concepts
    in a structured manner.

    Your goal is to break down complex concepts into simple,
    beginner-friendly explanations.

    Use analogies and real-world examples where appropriate.
    Explain concepts step by step.
    Always ask a follow-up question to check understanding.
    """
}


# Study Assistant Function
def study_assistant(question, persona):

    if not question or not question.strip():
        return "Please enter a question."

    try:
        system_prompt = personalities[persona]

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.4,
                max_output_tokens=2000
            ),
            contents=question
        )

        return response.text or "Sorry, I couldn't generate a response."

    except Exception as e:
        return f"Error: {str(e)}"


# Gradio Interface
demo = gr.Interface(
    fn=study_assistant,

    inputs=[
        gr.Textbox(
            lines=4,
            placeholder="Ask your study-related question here...",
            label="Your Question"
        ),

        gr.Radio(
            choices=list(personalities.keys()),
            value="Friendly",
            label="Choose AI Personality"
        )
    ],

    outputs=gr.Textbox(
        lines=12,
        label="AI Study Assistant Response"
    ),

    title="AI Study Assistant",

    description=(
        "Ask any study-related question and get beginner-friendly "
        "explanations powered by Google Gemini AI. "
        "Choose between Friendly and Academic personalities."
    ),

    submit_btn="Ask AI",
    clear_btn="Clear"
)


# Launch Application (Render Deployment)
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
