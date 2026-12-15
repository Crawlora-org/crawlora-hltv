# HLTV clients for Crawlora

Official Crawlora client packages for the hosted HLTV API. Access 16 API endpoints covering Counter-Strike fixtures, results, events, rankings, teams, players, coaches, transfers, and news from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape HLTV locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by HLTV or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/hltv`](javascript/README.md)
- Python: [`crawlora-hltv`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-hltv`](go.mod)
- Ruby: [`crawlora-hltv`](ruby/README.md)
- Java: [`net.crawlora:crawlora-hltv:0.1.0`](java/README.md)
- PHP: [`crawlora/hltv`](php/README.md)
- Rust: [`crawlora-hltv`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 16 selected public HLTV API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
