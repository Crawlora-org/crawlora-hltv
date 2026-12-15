import os

from crawlora_hltv import HLTVClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with HLTVClient(api_key=api_key) as client:
    matches = client.matches()
    print('matches', matches)
    search = client.search(query='Natus Vincere')
    print('search', search)
