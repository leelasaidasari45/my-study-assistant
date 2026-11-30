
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


# Clean and Simple CSS
custom_css = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.gradio-container {
    font-family: 'Inter', sans-serif !important;
    background: #f8fafc !important;
}

.main-container {
    max-width: 900px !important;
    margin: 0 auto !important;
    padding: 30px 20px !important;
}

/* Header */
.header {
    text-align: center;
    padding: 30px 10px;
    margin-bottom: 20px;
}

.header h1 {
    font-size: 32px !important;
    font-weight: 800 !important;
    color: #172554 !important;
    margin-bottom: 10px !important;
}

.header p {
    color: #64748b !important;
    font-size: 15px !important;
    margin: 0 !important;
}

/* Main section */
.main-card {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 16px !important;
    padding: 25px !important;
    box-shadow: 0 4px 15px rgba(15, 23, 42, 0.04) !important;
    margin-bottom: 20px !important;
}

/* Section headings */
.section-heading {
    color: #1e293b;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 15px;
}

/* Input */
textarea {
    border: 1px solid #cbd5e1 !important;
    border-radius: 10px !important;
    background: #ffffff !important;
    font-size: 14px !important;
}

textarea:focus {
    border-color: #4f46e5 !important;
    box-shadow: 0 0 0 2px rgba(79, 70, 229, 0.10) !important;
}

/* Radio buttons */
.gr-radio {
    gap: 15px !important;
}

/* Generate button */
.generate-btn {
    background: #4f46e5 !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 48px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    transition: 0.2s ease !important;
}

.generate-btn:hover {
    background: #4338ca !important;
}

/* Clear button */
.clear-btn {
    border-radius: 10px !important;
    min-height: 45px !important;
}

/* Output */
.output-box {
    background: #ffffff !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 10px !important;
    padding: 18px !important;
    min-height: 120px !important;
    line-height: 1.8 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 12px;
    padding: 20px 0;
}

/* Labels */
label {
    font-weight: 600 !important;
    color: #334155 !important;
}

/* Mobile responsive */
@media (max-width: 600px) {
    .main-container {
        padding: 15px 10px !important;
    }

    .header h1 {
        font-size: 25px !important;
    }

    .main-card {
        padding: 17px !important;
    }
}
"""


# Gradio UI
with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="indigo",
        secondary_hue="slate",
        neutral_hue="slate"
    ),
    css=custom_css,
    title="Study Assistant AI"
) as demo:

    with gr.Column(elem_classes=["main-container"]):

        # Header
        gr.HTML("""
        <div class="header">
            <h1>🎓 Study Assistant AI</h1>
            <p>Your personal AI learning companion. Learn smarter and understand better.</p>
        </div>
        """)

        # Question Section
        with gr.Group(elem_classes=["main-card"]):

            gr.HTML("""
            <div class="section-heading">
                💡 Ask Your Question
            </div>
            """)

            question = gr.Textbox(
                lines=5,
                placeholder="Enter your question here...\n\nExample: Explain machine learning in simple terms.",
                label="Your Question"
            )

            gr.HTML("""
            <div class="section-heading" style="margin-top: 20px;">
                🎭 Choose Your Learning Style
            </div>
            """)

            persona = gr.Radio(
                choices=["Friendly", "Academic"],
                value="Friendly",
                label="AI Personality",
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
                    value="Clear",
                    elem_classes=["clear-btn"],
                    scale=1
                )

        # Response Section
        with gr.Group(elem_classes=["main-card"]):

            gr.HTML("""
            <div class="section-heading">
                📖 Your Learning Response
            </div>
            """)

            output = gr.Markdown(
                value="Your answer will appear here once you ask a question.",
                elem_classes=["output-box"]
            )

        # Footer
        gr.HTML("""
        <div class="footer">
            Powered by Google Gemini AI | Built with Gradio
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
