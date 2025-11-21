from flask import Flask, request
from utils.generate_pdf import create_pdf
from utils.generate_image import create_image
from utils.enhance_image import enhance
from utils.generate_video import create_video

app = Flask(__name__)

@app.route("/api", methods=["POST"])
def api():
    action = request.form.get("action")
    prompt = request.form.get("prompt")

    if action == "pdf":
        return {"url": create_pdf(prompt)}

    if action == "image":
        return {"url": create_image(prompt)}

    if action == "enhance":
        file = request.files["file"]
        return {"url": enhance(file)}

    if action == "video":
        return {"url": create_video(prompt)}

    return {"error": "Invalid action"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)