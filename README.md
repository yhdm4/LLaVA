# LLaVA 多模态视觉问答 Demo

这个项目是一个基于本地 Ollama + LLaVA 模型的多模态视觉问答 Demo。用户可以在 Web 页面上传图片，并输入问题，模型会结合图片内容生成回答。

项目适合用来理解“视觉语言模型”的基本调用流程：图片输入、base64 编码、发送到多模态模型、返回文本回答。

## 功能

- 上传图片并预览。
- 输入关于图片的问题。
- 调用本地 Ollama 中的 LLaVA 模型。
- 返回中文或英文自然语言回答。
- 支持在侧边栏切换 Ollama 模型名称，例如 `llava`、`llava-phi3`。

## 项目结构

```text
.
├── app.py             # Streamlit Web 页面入口
├── llava_chain.py     # 图片转 base64，并调用 Ollama REST API
├── config.py          # Ollama 地址、默认模型名、默认问题等配置
├── requirements.txt   # Python 依赖
└── README.md
```

## 环境依赖

安装 Python 依赖：

```bash
pip install -r requirements.txt
```

项目依赖：

```text
requests
streamlit
Pillow
```

另外还需要本地安装并启动 Ollama。

## Ollama 准备

### 1. 安装 Ollama

到 Ollama 官网安装：

```text
https://ollama.com/
```

安装完成后确认 Ollama 服务可用：

```bash
ollama --version
```

### 2. 下载 LLaVA 模型

默认模型名是 `llava`，配置在 [config.py](./config.py) 中：

```python
MODEL_NAME = "llava"
```

下载模型：

```bash
ollama pull llava
```

也可以使用其他支持图片输入的模型，例如：

```bash
ollama pull llava-phi3
```

如果你换模型，需要在页面侧边栏输入对应模型名，或者修改 `config.py`。

### 3. 确认 Ollama 服务地址

默认地址：

```python
OLLAMA_BASE_URL = "http://localhost:11434"
```

如果你的 Ollama 服务端口不同，需要修改 [config.py](./config.py)。

## 运行方式

启动 Streamlit 页面：

```bash
streamlit run app.py
```

打开浏览器后：

1. 上传一张图片。
2. 输入问题，例如：`请用中文描述这张图片。`
3. 点击“开始回答”。
4. 等待模型返回结果。

## 核心流程

整体调用链如下：

```text
上传图片
-> PIL 读取图片
-> 临时保存为 png
-> 读取图片 bytes
-> base64 编码
-> 调用 Ollama /api/chat
-> LLaVA 生成回答
-> Streamlit 显示结果
```

[llava_chain.py](./llava_chain.py) 中的关键函数是：

```python
def ask_image(image_path, question, model_name=MODEL_NAME):
    ...
```

它会向 Ollama 发送如下结构的数据：

```python
payload = {
    "model": model_name,
    "messages": [
        {
            "role": "user",
            "content": question,
            "images": [image_base64]
        }
    ],
    "stream": False
}
```

其中 `images` 字段是 base64 编码后的图片内容。

## 文件说明

### app.py

Web 入口，负责：

- 页面布局
- 图片上传
- 问题输入
- 调用 `ask_image`
- 展示模型回答

### llava_chain.py

模型调用逻辑，负责：

- 将图片文件转成 base64
- 构造 Ollama `/api/chat` 请求
- 解析模型回答

### config.py

集中管理配置：

```python
OLLAMA_BASE_URL = "http://localhost:11434"
MODEL_NAME = "llava"
DEFAULT_QUESTION = "请用中文描述这张图片，并回答图中最重要的信息是什么？"
```

## 常见问题

### 1. 调用模型失败

先确认 Ollama 是否启动：

```bash
ollama list
```

再确认模型是否已下载：

```bash
ollama pull llava
```

### 2. 页面能打开，但回答很慢

LLaVA 是多模态模型，推理速度取决于机器配置。CPU 环境可能比较慢，GPU 或 Apple Silicon 会更快。

### 3. 模型名错误

如果侧边栏输入的模型名本地不存在，Ollama 会返回错误。可以用下面命令查看已有模型：

```bash
ollama list
```

## 可扩展方向

- 保存问答历史到 `outputs/qa_results.json`。
- 支持多轮图片问答。
- 支持批量图片分析。
- 增加模型回答的流式输出。
- 增加 OCR、目标检测等辅助信息。
- 增加图片压缩，减少大图请求耗时。
