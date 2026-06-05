import os
import tempfile
import streamlit as st
from PIL import Image

from llava_chain import ask_image
from config import DEFAULT_QUESTION, MODEL_NAME


st.set_page_config(
    page_title="LLaVA 多模态视觉问答",
    layout="wide"
)

st.title("LLaVA 多模态视觉问答 Demo")

st.write(
    "上传一张图片，然后输入问题。模型会结合图片内容和你的问题进行回答。"
)

with st.sidebar:
    st.header("配置")
    model_name = st.text_input("Ollama 模型名称", value=MODEL_NAME)
    st.caption("例如：llava、llava-phi3")
    st.warning("请确保本地 Ollama 已启动，并且已 pull 对应模型。")

uploaded_file = st.file_uploader(
    "上传图片",
    type=["jpg", "jpeg", "png", "webp"]
)

question = st.text_area(
    "请输入你的问题",
    value=DEFAULT_QUESTION,
    height=120
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("图片")
        st.image(image, use_container_width=True)

    with col2:
        st.subheader("问答")

        if st.button("开始回答"):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
                image.save(tmp.name)
                tmp_path = tmp.name

            try:
                with st.spinner("模型正在观察图片并生成回答..."):
                    answer = ask_image(
                        image_path=tmp_path,
                        question=question,
                        model_name=model_name
                    )

                st.success("回答完成")
                st.write(answer)

            except Exception as e:
                st.error(f"调用模型失败：{e}")

            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
else:
    st.info("请先上传一张图片。")