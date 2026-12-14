import json
from urllib.request import build_opener, ProxyHandler

from config import HTTP_URL

if __name__ == "__main__":
    with build_opener(ProxyHandler({})).open(HTTP_URL, timeout=3) as response:
        print(json.load(response))
