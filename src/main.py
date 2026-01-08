import gradio as gr

md_text = """
<div style="background-color: #e6f7ff; padding: 10px; border-radius: 5px;">
这段文字的背景是浅蓝色。  
### 是大法师地方 
</div>
"""

md_text = """
<div style="background-color: #f0f0f0; padding: 10px; border-radius: 5px;">
## 带背景色的标题

- 这是第一项
- 这是第二项
</div>
"""

import gradio as gr

# 使用 HTML 表格并固定列宽
html_table = """
<style>
.my-table {
  width: 100%;
  border-collapse: collapse;
}
.my-table th, .my-table td {
  border: 1px solid #ddd;
  padding: 8px;
}
.my-table td:last-child {
  white-space: pre-wrap; /* 自动换行 */
  word-break: break-word;
  max-width: 400px;     /* 最大宽度限制 */
}
</style>

<table class="my-table">
  <thead>
    <tr>
      <th style="width: 80px">列122222222</th>
      <th style="width: 80px">列23333</th>
      <th style="width: 80px">列3</th>
      <th style="width: 80px">列4</th>
      <th style="width: 80px">列5</th>
      <th style="width: 80px">列6</th>
      <th style="width: 80px">列7</th>
      <th>很长的内容列</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>内容A</td>
      <td>内容B</td>
      <td>内容C</td>
      <td>内容D</td>
      <td>内容E</td>
      <td>内容F</td>
      <td>内容G</td>
      <td>这是一段非常非常非常非常长的内容，会自动换行，不会撑开前面的列。</td>
    </tr>
  </tbody>
</table>
"""






with gr.Blocks(theme=gr.themes.Default(primary_hue=gr.themes.colors.red, secondary_hue=gr.themes.colors.pink)) as demo:
    gr.Markdown(html_table)

    with gr.Tab("Lion"):
        gr.Image("lion.jpg")
        gr.Button("New Lion")
    with gr.Tab("Tiger"):
        gr.Image("tiger.jpg")
        gr.Button("New Tiger")

    gr.Markdown(md_text)




demo.launch()