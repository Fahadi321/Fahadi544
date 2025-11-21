import openai, os, uuid

def create_image(prompt):
    os.makedirs("static/images", exist_ok=True)
    result = openai.images.generate(prompt=prompt, size="1024x1024")
    return result.data[0].url