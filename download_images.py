import urllib.request
import os

os.makedirs("e:/scss/img", exist_ok=True)

urls = {
    "renaissance.jpg": "https://images.unsplash.com/photo-1577083552431-6e5fd01aa342?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80",
    "modern.jpg": "https://images.unsplash.com/photo-1543857778-c4a1a3e0b2eb?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80",
    "egypt.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/King_Tut_exhibit_at_Pacific_Science_Center_-_02_%2820353086422%29.jpg/400px-King_Tut_exhibit_at_Pacific_Science_Center_-_02_%2820353086422%29.jpg"
}

for name, url in urls.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            with open(f"e:/scss/img/{name}", 'wb') as out_file:
                out_file.write(response.read())
        print(f"Downloaded {name}")
    except Exception as e:
        print(f"Failed {name}: {e}")
