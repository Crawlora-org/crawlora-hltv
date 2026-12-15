# crawlora-hltv — HLTV API client for Python

Python client for Crawlora's hosted HLTV API. It exposes 16 API endpoints covering Counter-Strike fixtures, results, events, rankings, teams, players, coaches, transfers, and news. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-python-homepage); the package does not run a browser or scrape
HLTV locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
HLTV or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-python-pricing)

## Install

```sh
python -m pip install crawlora-hltv
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_hltv import HLTVClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with HLTVClient(api_key=api_key) as client:
    result_1 = client.matches()
    print(result_1)
    result_2 = client.search(query='Natus Vincere')
    print(result_2)
```

The package also exports `Client` as an alias for `HLTVClient`. Operation
methods are available directly in snake_case and through the `hltv`
group. The async package client is `AsyncHLTVClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-hltv/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-hltv/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_hltv import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.matches()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-hltv/blob/main/examples/python.py) for a complete usage example.

## Supported HLTV API endpoints

This package exposes every route below through direct snake_case methods and the `hltv` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-hltv/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/hltv/coach` | `hltv-coach` | Get a Counter-Strike coach profile |
| `GET` | `/hltv/event` | `hltv-event` | Get a Counter-Strike event overview |
| `GET` | `/hltv/events` | `hltv-events` | Get the Counter-Strike event calendar |
| `GET` | `/hltv/events-archive` | `hltv-events-archive` | Get the archive of played Counter-Strike events |
| `GET` | `/hltv/match` | `hltv-match` | Get a Counter-Strike match detail page |
| `GET` | `/hltv/matches` | `hltv-matches` | Get live and upcoming Counter-Strike 2 matches |
| `GET` | `/hltv/news` | `hltv-news` | Get the latest Counter-Strike news from HLTV |
| `GET` | `/hltv/news-article` | `hltv-news-article` | Get one HLTV news article |
| `GET` | `/hltv/player` | `hltv-player` | Get a Counter-Strike player profile |
| `GET` | `/hltv/rankings` | `hltv-rankings` | Get the HLTV world team ranking |
| `GET` | `/hltv/results` | `hltv-results` | Get finished Counter-Strike 2 match results |
| `GET` | `/hltv/search` | `hltv-search` | Search HLTV for players, teams and articles |
| `GET` | `/hltv/team` | `hltv-team` | Get a Counter-Strike team profile |
| `GET` | `/hltv/transfers` | `hltv-transfers` | Get the latest Counter-Strike player transfers |
| `GET` | `/hltv/valve-ranking` | `hltv-valve-ranking` | Get the Valve Counter-Strike team ranking |
| `GET` | `/hltv/valve-ranking-details` | `hltv-valve-ranking-details` | Get one team's Valve ranking (VRS) point breakdown |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
