# import requests
# import uuid

# def download_file(url):
#     filename = f"downloads/{uuid.uuid4()}"
#     r = requests.get(url,stream=True)
#     with open(filename,"wb") as f:
#         for chunk in r.iter_content(8192):
#             f.write(chunk)
#     return filename


