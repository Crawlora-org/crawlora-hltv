# @crawlora-org/hltv — HLTV API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted HLTV API.
It exposes 16 API endpoints for Counter-Strike fixtures, results, events, rankings, teams, players, coaches, transfers, and news through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-javascript-homepage). It does not run a browser or scrape HLTV locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by HLTV or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-javascript-pricing)

## Install

```sh
npm install @crawlora-org/hltv
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { HLTVClient } from "@crawlora-org/hltv";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new HLTVClient({ apiKey });
const result1 = await client.matches({});
console.log(result1);
const result2 = await client.search({ query: "Natus Vincere" });
console.log(result2);
```

The client also exports `Client` as an alias for `HLTVClient`. Operation
methods are available directly in camelCase and through the `hltv`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-hltv/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-hltv/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported HLTV API endpoints

This package exposes each route below as a direct method and through the `hltv` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-hltv/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
