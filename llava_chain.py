import base64
import requests

from config import OLLAMA_BASE_URL, MODEL_NAME


def image_to_base64(image_path):
    """
    把本地图片转成 base64 字符串。
    Ollama REST API 的 images 字段需要 base64 图片。
    """
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    image_base64 = base64.b64encode(image_bytes).decode("utf-8")
    return image_base64


def ask_image(image_path, question, model_name=MODEL_NAME):
    """
    输入图片路径和问题，调用 Ollama 多模态模型回答。
    """
    url = f"{OLLAMA_BASE_URL}/api/chat"

    image_base64 = image_to_base64(image_path)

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

    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()

    data = response.json()

    return data["message"]["content"]


if __name__ == "__main__":
    image_path = "data/images/test.jpg"
    question = "这张图片里有什么？请用中文回答。"

    answer = ask_image(image_path, question)

    print("问题：", question)
    print("回答：")
    print(answer)