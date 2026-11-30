
import gradio as gr
from google import genai
from google.genai import types
import os

# Gemini API Configuration
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# AI Personalities
personalities = {
    "Friendly": """
    You are a friendly, enthusiastic, and highly encouraging Study Assistant.
    Break down complex concepts into simple, beginner-friendly explanations.
    Use analogies and real-world examples.
    Always ask a follow-up question to check understanding.
    """,

    "Academic": """
    You are a strictly academic, highly detailed, and professional university Professor.
    Use precise, formal terminology and structured explanations.
    Break down complex concepts into beginner-friendly explanations.
    Use relevant examples and analogies.
    Always ask a follow-up question to check understanding.
    """
}


# Study Assistant Function
def study_assistant(question, persona):
    if not question or not question.strip():
        return "⚠️ Please enter a question before generating an answer."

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

        return response.text or "No response generated. Please try again."

    except Exception as e:
        return f"Something went wrong: {str(e)}"


# Custom CSS
custom_css = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.gradio-container {
    font-family: 'Inter', sans-serif !important;
    background: #f5f7fc !important;
}

.main-wrap {
    max-width: 1100px !important;
    margin: auto !important;
}

.hero {
    text-align: center;
    padding: 45px 20px 30px;
    background: linear-gradient(135deg, #312e81, #4f46e5, #7c3aed);
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 12px 35px rgba(79, 70, 229, 0.2);
}

.hero h1 {
    font-size: 38px !important;
    font-weight: 800 !important;
    margin-bottom: 10px !important;
    color: white !important;
}

.hero p {
    font-size: 15px;
    color: #e0e7ff;
    margin: 0;
}

.section-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 5px 20px rgba(0,0,0,0.04);
    margin-bottom: 18px;
}

.section-title {
    font-size: 19px;
    font-weight: 700;
    color: #1e1b4b;
    margin-bottom: 15px;
}

textarea {
    border-radius: 12px !important;
    border: 1px solid #dbe1ee !important;
    font-size: 15px !important;
}

textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.12) !important;
}

.generate-btn {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    min-height: 50px !important;
    transition: 0.2s ease !important;
}

.generate-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(79,70,229,0.25);
}

.clear-btn {
    border-radius: 12px !important;
    min-height: 45px !important;
}

.output-box textarea {
    background: #fafbff !important;
    line-height: 1.7 !important;
}

.footer {
    text-align: center;
    color: #8b90a0;
    font-size: 12px;
    padding: 20px;
}

label {
    font-weight: 600 !important;
}
"""


# Modern Gradio UI
with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="indigo",
        secondary_hue="violet",
        neutral_hue="slate",
        radius_size="lg"
    ),
    css=custom_css,
    title="Study Assistant AI"
) as demo:

    with gr.Column(elem_classes=["main-wrap"]):

        # Hero Section
        gr.HTML("""
        <div class="hero">
            <h1>🎓 Study Assistant AI</h1>
            <p>Your personal AI learning companion. Learn smarter, understand better.</p>
        </div>
        """)

        # Question Section
        with gr.Group(elem_classes=["section-card"]):

            gr.HTML("""
            <div class="section-title">
                💡 Ask Your Question
            </div>
            """)

            question = gr.Textbox(
                lines=5,
                placeholder="What would you like to learn today?\n\nExample: Explain machine learning in simple terms...",
                label="Your Question",
                show_copy_button=True
            )

            gr.HTML("""
            <div class="section-title" style="margin-top:15px;">
                🎭 Choose Your Learning Style
            </div>
            """)

            persona = gr.Radio(
                choices=["Friendly", "Academic"],
                value="Friendly",
                label="Select AI Personality",
                info="Friendly: Simple and engaging | Academic: Detailed and professional"
            )

            with gr.Row():
                generate_btn = gr.Button(
                    "✨ Generate Answer",
                    variant="primary",
                    elem_classes=["generate-btn"],
                    scale=4
                )

                clear_btn = gr.ClearButton(
                    components=[question],
                    value="🗑️ Clear",
                    elem_classes=["clear-btn"],
                    scale=1
                )

        # Response Section
        with gr.Group(elem_classes=["section-card"]):

            gr.HTML("""
            <div class="section-title">
                📖 Your Learning Response
            </div>
            """)

            output = gr.Markdown(
                value="✨ Your answer will appear here. Ask a question to get started!",
                elem_classes=["output-box"]
            )

        # Footer
        gr.HTML("""
        <div class="footer">
            Powered by Google Gemini AI | Built with Gradio ❤️
        </div>
        """)

    # Button Events
    generate_btn.click(
        fn=study_assistant,
        inputs=[question, persona],
        outputs=output
    )

    question.submit(
        fn=study_assistant,
        inputs=[question, persona],
        outputs=output
    )

demo.queue().launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
