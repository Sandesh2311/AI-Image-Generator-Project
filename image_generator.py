import os
import requests
from dotenv import load_dotenv
import webbrowser
import os

def open_surprise_image():
    image_path = os.path.abspath("surprise/most beautiful girl in the world.jpeg")
    webbrowser.open(image_path)

load_dotenv()

POLLINATIONS_URL = "https://image.pollinations.ai/prompt/"


def generate_image(prompt):
    print("🎨 Generating image")

    safe_prompt = prompt.replace(" ", "%20")
    url = f"{POLLINATIONS_URL}{safe_prompt}?width=1024&height=1024&seed=100"

    response = requests.get(url, timeout=60)

    if response.status_code != 200:
        print("❌ Error generating image")
        return

    os.makedirs("images", exist_ok=True)
    file_path = "images/generated.png"

    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"✅ Image saved as {file_path}")
    webbrowser.open(os.path.abspath(file_path))


if __name__ == "__main__":
    prompt = input("🖌️ Enter image prompt: ").strip().lower()


    generate_image(prompt)


