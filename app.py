import os
import gradio as gr
from google import genai
from google.genai import types

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

personalities = {
    "Friendly": """You are a friendly, enthusiastic, and highly encouraging Study Assistant.
    Your goal is to break down complex concepts into simple, beginner-friendly explanations.
    Use analogies and real-world examples that beginners can relate to.
    Always ask a follow-up question to check understanding""",
    "Academic": """You are a strictly academic, highly detailed, and professional university Professor.
    Use precise, formal terminology, cite key concepts and structure your response.
    Your goal is to break down complex concepts into simple, beginner-friendly explanations.
    Use analogies and real-world examples that beginners can relate to.
    Always ask a follow-up question to check understanding""",
}


def study_assistant(question, persona):
    if not question or not question.strip():
        return "Type a question above and I'll walk you through it."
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
        return response.text
    except Exception as e:
        return f"Something went wrong while getting an answer. Check your API key and connection, then try again.\n\n`{e}`"


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;500;700&family=Newsreader:opsz,wght@6..72,400;500&display=swap');

:root, .gradio-container {
    --ink: #1c2333;
    --muted: #7a8296;
    --accent: #3d5afe;
    --accent-soft: #e9edff;
    --paper: #fafbfd;
}

body, .gradio-container {
    background: var(--paper) !important;
    font-family: 'Bricolage Grotesque', system-ui, sans-serif !important;
    color: var(--ink);
}

footer { display: none !important; }

#app {
    max-width: 680px;
    margin: 0 auto;
    padding: 72px 20px 96px;
}

/* strip every box Gradio adds */
#app .block, #app .form, #app .gr-group, #app .prose,
#app .wrap, #app .container {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding-left: 0 !important;
    padding-right: 0 !important;
}

#title h1 {
    font-size: 2.6rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    margin: 0 0 8px;
    color: var(--ink);
}
#title p {
    color: var(--muted);
    font-size: 1.05rem;
    margin: 0 0 48px;
}

/* question: just a line, no box */
#question textarea {
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid #dfe3ec !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    font-family: 'Bricolage Grotesque', sans-serif !important;
    font-size: 1.35rem !important;
    line-height: 1.5;
    padding: 8px 0 14px !important;
    color: var(--ink) !important;
    transition: border-color .2s;
}
#question textarea:focus { border-bottom-color: var(--accent) !important; }
#question textarea::placeholder { color: #b3b9c8; }
#question label span, #persona legend, #persona label > span:first-child {
    display: none !important;
}

/* personality: plain text choices, active one underlined in accent */
#persona { margin: 28px 0 8px; }
#persona .wrap { gap: 28px !important; display: flex; }
#persona label {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 4px 0 !important;
    cursor: pointer;
    font-size: 1rem;
    color: var(--muted);
    border-bottom: 2px solid transparent !important;
    transition: color .2s, border-color .2s;
}
#persona label span { font-family: 'Bricolage Grotesque', sans-serif !important; }
#persona label.selected, #persona label:has(input:checked) {
    color: var(--accent) !important;
    border-bottom-color: var(--accent) !important;
    font-weight: 500;
}
#persona input[type=radio] { display: none !important; }

/* button: a single soft pill */
#ask {
    background: var(--accent) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 999px !important;
    padding: 14px 34px !important;
    font-family: 'Bricolage Grotesque', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    width: auto !important;
    min-width: 0 !important;
    box-shadow: none !important;
    margin-top: 24px;
    transition: transform .15s, background .2s;
}
#ask:hover { background: #2f48d9 !important; transform: translateY(-1px); }
#ask:focus-visible { outline: 3px solid var(--accent-soft); outline-offset: 2px; }

/* answer: open prose, no container */
#answer {
    margin-top: 56px;
    font-family: 'Newsreader', Georgia, serif !important;
    font-size: 1.2rem;
    line-height: 1.75;
    color: var(--ink);
}
#answer p, #answer li { font-family: 'Newsreader', Georgia, serif !important; font-size: 1.2rem; }
#answer h1, #answer h2, #answer h3 {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    letter-spacing: -0.02em;
    margin-top: 1.6em;
}
#answer code { background: var(--accent-soft); color: var(--accent); padding: 2px 6px; border-radius: 6px; }
#answer pre { background: var(--accent-soft) !important; border: none !important; border-radius: 12px; padding: 16px !important; }
#answer .generating, #answer.pending { border: none !important; }

@media (max-width: 600px) {
    #app { padding-top: 40px; }
    #title h1 { font-size: 2rem; }
}
"""

theme = gr.themes.Base(font=[gr.themes.GoogleFont("Bricolage Grotesque"), "sans-serif"])

with gr.Blocks(css=CSS, theme=theme, title="Study Assistant") as demo:
    with gr.Column(elem_id="app"):
        gr.Markdown(
            "# Study Assistant\nAsk anything you're trying to understand.",
            elem_id="title",
        )
        question = gr.Textbox(
            lines=2,
            max_lines=6,
            placeholder="What would you like to learn today?",
            show_label=False,
            container=False,
            elem_id="question",
        )
        persona = gr.Radio(
            choices=list(personalities.keys()),
            value="Friendly",
            show_label=False,
            container=False,
            elem_id="persona",
        )
        ask = gr.Button("Ask", elem_id="ask")
        answer = gr.Markdown(elem_id="answer", show_label=False)

    ask.click(study_assistant, [question, persona], answer, show_progress="minimal")
    question.submit(study_assistant, [question, persona], answer, show_progress="minimal")

demo.launch(debug=True)
