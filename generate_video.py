import requests

def create_video(prompt):
    API_KEY = "YOUR_PIKA_LABS_KEY"
    url = "https://api.pika.art/v1/videos"

    response = requests.post(
        url,
        json={"prompt": prompt},
        headers={"Authorization": f"Bearer {API_KEY}"}
    )

    data = response.json()
    return data.get("video_url", "")