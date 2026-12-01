
import gradio as gr
from google import genai
from google.genai import types
import os

# ---------------- GEMINI API CONFIGURATION ----------------

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ---------------- AI PERSONALITIES ----------------

personalities = {
    "Friendly": """
    You are a friendly, enthusiastic, and highly encouraging Study Assistant.

    Your goal is to break down complex concepts into simple,
    beginner-friendly explanations.

    Use analogies and real-world examples that beginners can relate to.

    Always ask a follow-up question to check understanding.
    """,

    "Academic": """
    You are a strictly academic, highly detailed, and professional
    university Professor.

    Use precise, formal terminology and structure your responses.

    Break down complex concepts into simple, beginner-friendly
    explanations.

    Use analogies and real-world examples where appropriate.

    Always ask a follow-up question to check understanding.
    """
}


# ---------------- STUDY ASSISTANT FUNCTION ----------------

def study_assistant(question, persona):

    if not question or not question.strip():
        return "Type a question above, then press **Get answer**."

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",

            config=types.GenerateContentConfig(
                system_instruction=personalities[persona],
                temperature=0.4,
                max_output_tokens=2000,
            ),

            contents=question,
        )

        return response.text or "No response received. Please try again."

    except Exception as e:
        return (
            f"Something went wrong: {str(e)}\n\n"
            "Please check your Gemini API key and try again."
        )


# ---------------- CUSTOM CSS ----------------

CSS = """
:root {
    --paper: #FBFAF8;
    --ink: #1F2622;
    --muted: #7C867F;
    --accent: #2E6B4E;
    --accent-dark: #1F4F3A;
    --line: #D9DDD8;
}

body, .gradio-container {
    background: var(--paper) !important;
    color: var(--ink) !important;
    font-family: 'Georgia', 'Iowan Old Style', serif !important;
}

.gradio-container {
    max-width: 680px !important;
    margin: 0 auto !important;
    padding: 64px 24px 96px !important;
}

.block, .form, .gap, .prose, .panel, .wrap, .container {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* Heading */

#title h1 {
    font-size: 2.6rem;
    font-weight: 400;
    letter-spacing: -0.02em;
    margin: 0 0 6px;
    color: var(--ink);
}

#title p {
    color: var(--muted);
    font-size: 1.05rem;
    margin: 0 0 48px;
}

/* Labels */

label > span, .block-label,
label span[data-testid="block-info"] {
    color: var(--muted) !important;
    font-family: system-ui, sans-serif !important;
    font-size: 0.85rem !important;
    background: transparent !important;
}

/* Question Input */

#question textarea {
    background: transparent !important;
    border: none !important;
    border-bottom: 1.5px solid var(--line) !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    font-family: 'Georgia', serif !important;
    font-size: 1.25rem !important;
    line-height: 1.6 !important;
    color: var(--ink) !important;
    padding: 10px 0 !important;
    transition: border-color .2s;
}

#question textarea:focus {
    border-bottom-color: var(--accent) !important;
    outline: none !important;
}

#question textarea::placeholder {
    color: #B3BAB5;
}

/* Personality Selection */

#persona .wrap {
    display: flex;
    gap: 28px;
    padding: 0 !important;
}

#persona label {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 4px 0 !important;
    color: var(--muted) !important;
    font-family: 'Georgia', serif !important;
    font-size: 1.1rem !important;
    cursor: pointer;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
}

#persona label span {
    color: inherit !important;
    font-size: inherit !important;
}

#persona label.selected {
    color: var(--accent) !important;
    border-bottom: 2px solid var(--accent) !important;
}

#persona input[type="radio"] {
    display: none !important;
}

/* Button */

#go {
    background: var(--accent) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 999px !important;
    box-shadow: none !important;
    font-family: system-ui, sans-serif !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    padding: 12px 28px !important;
    width: auto !important;
    min-width: 0 !important;
    transition: background .2s;
}

#go:hover {
    background: var(--accent-dark) !important;
}

/* Answer Section */

#answer {
    margin-top: 40px;
    font-size: 1.1rem;
    line-height: 1.75;
    color: var(--ink);
    min-height: 60px;
}

#answer p, #answer li {
    max-width: 62ch;
}

#answer h1, #answer h2, #answer h3 {
    font-weight: 500;
    color: var(--accent-dark);
}

#answer code {
    background: #EEF1EC !important;
    border: none !important;
    border-radius: 4px;
    padding: 1px 5px;
}

#answer pre {
    background: #EEF1EC !important;
    border: none !important;
    border-radius: 8px;
}

footer {
    display: none !important;
}
"""


# ---------------- GRADIO THEME ----------------

theme = gr.themes.Base(
    primary_hue=gr.themes.colors.emerald,
    neutral_hue=gr.themes.colors.stone,
)


# ---------------- GRADIO APPLICATION ----------------

with gr.Blocks(title="Study Assistant") as demo:

    gr.Markdown(
        "# Study Assistant\n"
        "Ask anything. Pick how you want it explained.",
        elem_id="title",
    )

    question = gr.Textbox(
        lines=3,
        placeholder="What would you like to understand?",
        label="Your question",
        elem_id="question",
    )

    persona = gr.Radio(
        choices=list(personalities.keys()),
        value="Friendly",
        label="Explain it in a way that is",
        elem_id="persona",
    )

    go = gr.Button(
        "Get answer",
        elem_id="go",
    )

    answer = gr.Markdown(
        elem_id="answer",
    )

    go.click(
        fn=study_assistant,
        inputs=[question, persona],
        outputs=answer,
        show_progress="minimal",
    )


# ---------------- LAUNCH APPLICATION ----------------

if __name__ == "__main__":

    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
        theme=theme,
        css=CSS,
        debug=True,
    )
