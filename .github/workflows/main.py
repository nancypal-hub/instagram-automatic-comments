import os
import urllib.request
import json

token = os.getenv("INSTAGRAM_ACCESS_TOKEN")

if not token:
    print("Instagram API token missing")
else:
    url = f"https://graph.instagram.com/me?fields=id,username&access_token={token}"

    try:
        response = urllib.request.urlopen(url)
        data = json.loads(response.read())
        print("API connection successful")
        print(data)
    except Exception as e:
        print("API connection failed")
        print(e)
