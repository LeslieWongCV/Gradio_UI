import gradio as gr
import pandas as pd
from io import StringIO
import html
import random

# ========================
# 模拟 OCR（换成你真实 OCR）
# ========================
def fake_ocr(pdf_file):
    pages = []
    for i in range(random.randint(2,4)):
        pages.append({
            "type": ["text","table","text"],
            "content": [
                f"### Page {i+1}\nThis is some extracted text.",
                "Name,Score\nAlice,90\nBob,88\nCharlie,91",
                "Footer information."
            ]
        })
    return pages

# ========================
# HTML Viewer Renderer
# ========================
def render_html_viewer(ocr_pages):
    out = "<div style='max-height:90vh;overflow:auto;padding:8px'>"

    for i, page in enumerate(ocr_pages):
        out += f"""
        <details style='margin-bottom:10px'>
            <summary style='font-weight:bold;font-size:16px'>📄 Page {i+1}</summary>
            <div style='padding:8px'>
        """

        for t, c in zip(page["type"], page["content"]):
            if t == "text":
                out += f"<div style='white-space:pre-wrap;margin-bottom:8px'>{html.escape(c)}</div>"

            elif t == "table":
                df = pd.read_csv(StringIO(c))
                out += (
                    "<div style='overflow-x:auto;margin-bottom:8px'>"
                    + df.to_html(index=False, border=1)
                    + "</div>"
                )

        out += "</div></details>"

    out += "</div>"
    return out

# ========================
# Gradio UI
# ========================
with gr.Blocks() as demo:
    gr.Markdown("## 📄 PDF OCR Viewer")

    with gr.Tab("OCR Browser"):
        with gr.Row():
            pdf_input = gr.File(label="Upload PDF", file_types=[".pdf"])
            result_html = gr.HTML(label="OCR Result")

    pdf_input.change(
        fn=lambda f: render_html_viewer(fake_ocr(f)),
        inputs=pdf_input,
        outputs=result_html
    )

demo.launch()
