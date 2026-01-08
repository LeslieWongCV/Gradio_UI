import gradio as gr
import PyPDF2
from typing import List, Dict
import io

def process_pdf_ocr(pdf_file):
    """
    模拟OCR处理PDF文件
    实际使用时替换为真实的OCR处理逻辑
    """
    if pdf_file is None:
        return []
    
    # 这里是模拟的OCR结果
    # 实际使用时替换为你的OCR处理代码
    mock_ocr_result = [
        {
            "page": 1,
            "type": ["text", "table", "text"],
            "content": [
                "这是第一页的文本内容，介绍了产品的基本信息和背景。",
                "产品名称,价格,库存\niPhone 14,5999,100\nSamsung S23,4999,80\nXiaomi 13,3999,120",
                "以上是产品列表的详细信息。"
            ]
        },
        {
            "page": 2,
            "type": ["text", "table"],
            "content": [
                "第二页包含了销售数据分析。",
                "月份,销量,收入\n一月,1500,8998500\n二月,1800,10798200\n三月,2000,11998000"
            ]
        },
        {
            "page": 3,
            "type": ["text", "text"],
            "content": [
                "第三页是总结部分。",
                "通过以上数据可以看出，销售趋势呈现稳定增长态势。"
            ]
        }
    ]
    
    return mock_ocr_result

def render_content_item(content_type: str, content: str) -> str:
    """
    根据内容类型渲染单个内容项
    """
    if content_type == "table":
        # 将CSV格式的表格转换为HTML表格
        lines = content.strip().split('\n')
        if len(lines) == 0:
            return ""
        
        html = '<table style="border-collapse: collapse; width: 100%; margin: 10px 0;">'
        
        # 表头
        headers = lines[0].split(',')
        html += '<tr style="background-color: #f0f0f0;">'
        for header in headers:
            html += f'<th style="border: 1px solid #ddd; padding: 8px; text-align: left;">{header.strip()}</th>'
        html += '</tr>'
        
        # 表格内容
        for line in lines[1:]:
            cells = line.split(',')
            html += '<tr>'
            for cell in cells:
                html += f'<td style="border: 1px solid #ddd; padding: 8px;">{cell.strip()}</td>'
            html += '</tr>'
        
        html += '</table>'
        return html
    else:  # text
        return f'<p style="margin: 10px 0; line-height: 1.6;">{content}</p>'

def render_ocr_results(ocr_results: List[Dict]) -> str:
    """
    将OCR结果渲染为HTML格式
    """
    if not ocr_results:
        return "<p>暂无内容</p>"
    
    html = ""
    
    for page_data in ocr_results:
        page_num = page_data.get("page", "未知")
        types = page_data.get("type", [])
        contents = page_data.get("content", [])
        
        # 为每一页创建一个可折叠的区域
        page_html = f"""
        <details open style="margin-bottom: 20px; border: 1px solid #ddd; border-radius: 5px; padding: 10px;">
            <summary style="cursor: pointer; font-weight: bold; font-size: 16px; padding: 10px; background-color: #f8f9fa; margin: -10px -10px 10px -10px; border-radius: 5px 5px 0 0;">
                📄 第 {page_num} 页
            </summary>
            <div style="padding: 10px;">
        """
        
        # 渲染该页的所有内容
        for content_type, content in zip(types, contents):
            page_html += render_content_item(content_type, content)
        
        page_html += """
            </div>
        </details>
        """
        
        html += page_html
    
    return html

def process_and_display(pdf_file):
    """
    处理PDF并返回渲染后的结果
    """
    if pdf_file is None:
        return "<p style='color: #666;'>请先上传PDF文件</p>"
    
    # 执行OCR处理
    ocr_results = process_pdf_ocr(pdf_file)
    
    # 渲染结果
    rendered_html = render_ocr_results(ocr_results)
    
    return rendered_html

# 创建Gradio界面
with gr.Blocks(title="PDF OCR 处理") as demo:
    gr.Markdown("# PDF OCR 处理与展示")
    
    with gr.Tab("OCR 处理"):
        with gr.Row():
            # 左侧：上传PDF
            with gr.Column(scale=1):
                pdf_input = gr.File(
                    label="上传PDF文件",
                    file_types=[".pdf"],
                    type="filepath"
                )
                process_btn = gr.Button("开始OCR处理", variant="primary")
                
                gr.Markdown("""
                ### 使用说明
                1. 上传PDF文件
                2. 点击"开始OCR处理"按钮
                3. 在右侧查看处理结果
                
                **注意**: 当前使用模拟数据演示，实际使用时请替换为真实的OCR处理代码。
                """)
            
            # 右侧：显示OCR结果
            with gr.Column(scale=2):
                ocr_output = gr.HTML(
                    label="OCR结果",
                    value="<p style='color: #666;'>请先上传PDF文件并点击处理按钮</p>"
                )
        
        # 绑定处理事件
        process_btn.click(
            fn=process_and_display,
            inputs=[pdf_input],
            outputs=[ocr_output]
        )
        
        # 也可以在上传时自动处理
        pdf_input.change(
            fn=process_and_display,
            inputs=[pdf_input],
            outputs=[ocr_output]
        )

# 启动应用
if __name__ == "__main__":
    demo.launch()