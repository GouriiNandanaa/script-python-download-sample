import requests
import os
import uuid


DOWNLOAD_DIR = "downloads"


def download_file(url: str):

    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    filename = str(uuid.uuid4())

    filepath = os.path.join(DOWNLOAD_DIR, filename)

    response = requests.get(url, stream=True)

    response.raise_for_status()

    with open(filepath, "wb") as file:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                file.write(chunk)

    return filepath