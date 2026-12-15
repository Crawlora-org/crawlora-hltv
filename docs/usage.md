# HLTV API endpoint reference and client usage

This reference lists all 16 public HLTV API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/hltv`, `crawlora-hltv`, and `crawlora-hltv` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape HLTV locally; Crawlora is independent from and not endorsed by HLTV or its owners.

The package tracks the public API contract revision `sha256:10e34969cf5d75f7298389175ee89fca7bc2c7876cf9cf2e4478393f3bbacd07` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `hltv`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)

Availability varies by endpoint. Crawlora may return HTTP 503 when an HLTV resource is temporarily unavailable. Use the news example to verify your setup and retry a 503 later.

## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `coach` | `coach` | `hltv.coach` | `GET /hltv/coach` | `id` (query, required), `slug` (query, optional) | Get a Counter-Strike coach profile |
| `event` | `event` | `hltv.event` | `GET /hltv/event` | `id` (query, required), `slug` (query, optional) | Get a Counter-Strike event overview |
| `events` | `events` | `hltv.events` | `GET /hltv/events` | — | Get the Counter-Strike event calendar |
| `eventsArchive` | `events_archive` | `hltv.events_archive` | `GET /hltv/events-archive` | `start_date` (query, optional), `end_date` (query, optional), `event_type` (query, optional; values: `MAJOR`, `INTLLAN`, `REGIONALLAN`, `LOCALLAN`, `ONLINE`, `OTHER`), `game_type` (query, optional; values: `CS16`), `valve_ranked` (query, optional; values: `RANKED`, `UNRANKED`), `prize_min` (query, optional), `prize_max` (query, optional), `team` (query, optional), `require_all_teams` (query, optional), `player` (query, optional), `require_all_players` (query, optional), `offset` (query, optional) | Get the archive of played Counter-Strike events |
| `match` | `match` | `hltv.match_` | `GET /hltv/match` | `id` (query, required), `slug` (query, optional) | Get a Counter-Strike match detail page |
| `matches` | `matches` | `hltv.matches` | `GET /hltv/matches` | — | Get live and upcoming Counter-Strike 2 matches |
| `news` | `news` | `hltv.news` | `GET /hltv/news` | — | Get the latest Counter-Strike news from HLTV |
| `newsArticle` | `news_article` | `hltv.news_article` | `GET /hltv/news-article` | `id` (query, required), `slug` (query, optional) | Get one HLTV news article |
| `player` | `player` | `hltv.player` | `GET /hltv/player` | `id` (query, required), `slug` (query, optional) | Get a Counter-Strike player profile |
| `rankings` | `rankings` | `hltv.rankings` | `GET /hltv/rankings` | `date` (query, optional), `country` (query, optional) | Get the HLTV world team ranking |
| `results` | `results` | `hltv.results` | `GET /hltv/results` | `offset` (query, optional), `event` (query, optional), `team` (query, optional), `player` (query, optional), `opponent` (query, optional), `best_of` (query, optional; values: `1`, `3`, `5`), `playoff_match_type` (query, optional; values: `GRAND_FINAL`, `PLAYOFFS`, `PRE_PLAYOFF`), `valve_ranked` (query, optional; values: `RANKED`, `UNRANKED`), `map` (query, optional), `stars` (query, optional; values: `1`, `2`, `3`, `4`, `5`) | Get finished Counter-Strike 2 match results |
| `search` | `search` | `hltv.search` | `GET /hltv/search` | `query` (query, required) | Search HLTV for players, teams and articles |
| `team` | `team` | `hltv.team` | `GET /hltv/team` | `id` (query, required), `slug` (query, optional) | Get a Counter-Strike team profile |
| `transfers` | `transfers` | `hltv.transfers` | `GET /hltv/transfers` | `page` (query, optional) | Get the latest Counter-Strike player transfers |
| `valveRanking` | `valve_ranking` | `hltv.valve_ranking` | `GET /hltv/valve-ranking` | `date` (query, optional), `region` (query, optional) | Get the Valve Counter-Strike team ranking |
| `valveRankingDetails` | `valve_ranking_details` | `hltv.valve_ranking_details` | `GET /hltv/valve-ranking-details` | `date` (query, optional), `team_id` (query, optional), `lineup` (query, optional) | Get one team's Valve ranking (VRS) point breakdown |

## Client forms

- JavaScript: import `HLTVClient` (also exported as `Client`) from `@crawlora-org/hltv`; use `new HLTVClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `HLTVClient` (also exported as `Client`) from `crawlora_hltv`; use `with HLTVClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncHLTVClient`, used with `async with` and `await`.
- Rust: add `crawlora-hltv` with Cargo; import `Client` and the generated operation parameter struct, then call `client.hltv.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-hltv/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
