# Crawlora HLTV JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `16`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hltv | `hltv.coach` | `hltv-coach` | `GET /hltv/coach` | `id` (query number required)<br>`slug` (query string) | `ApiKeyAuth` | `HltvCoachResponse` |  |
| hltv | `hltv.event` | `hltv-event` | `GET /hltv/event` | `id` (query number required)<br>`slug` (query string) | `ApiKeyAuth` | `HltvEventResponse` |  |
| hltv | `hltv.events` | `hltv-events` | `GET /hltv/events` | none | `ApiKeyAuth` | `HltvEventsResponse` |  |
| hltv | `hltv.eventsArchive` | `hltv-events-archive` | `GET /hltv/events-archive` | `start_date` (query string)<br>`end_date` (query string)<br>`event_type` (query Array<"MAJOR" \| "INTLLAN" \| "REGIONALLAN" \| "LOCALLAN" \| "ONLINE" \| "OTHER">)<br>`game_type` (query "CS16")<br>`valve_ranked` (query "RANKED" \| "UNRANKED")<br>`prize_min` (query number)<br>`prize_max` (query number)<br>`team` (query Array<number>)<br>`require_all_teams` (query boolean)<br>`player` (query Array<number>)<br>`require_all_players` (query boolean)<br>`offset` (query number) | `ApiKeyAuth` | `HltvEventsArchiveResponse` |  |
| hltv | `hltv.match` | `hltv-match` | `GET /hltv/match` | `id` (query number required)<br>`slug` (query string) | `ApiKeyAuth` | `HltvMatchResponse` |  |
| hltv | `hltv.matches` | `hltv-matches` | `GET /hltv/matches` | none | `ApiKeyAuth` | `HltvMatchesResponse` |  |
| hltv | `hltv.news` | `hltv-news` | `GET /hltv/news` | none | `ApiKeyAuth` | `HltvNewsResponse` |  |
| hltv | `hltv.newsArticle` | `hltv-news-article` | `GET /hltv/news-article` | `id` (query number required)<br>`slug` (query string) | `ApiKeyAuth` | `HltvNewsArticleResponse` |  |
| hltv | `hltv.player` | `hltv-player` | `GET /hltv/player` | `id` (query number required)<br>`slug` (query string) | `ApiKeyAuth` | `HltvPlayerResponse` |  |
| hltv | `hltv.rankings` | `hltv-rankings` | `GET /hltv/rankings` | `date` (query string)<br>`country` (query string) | `ApiKeyAuth` | `HltvRankingsResponse` |  |
| hltv | `hltv.results` | `hltv-results` | `GET /hltv/results` | `offset` (query number)<br>`event` (query number)<br>`team` (query number)<br>`player` (query number)<br>`opponent` (query number)<br>`best_of` (query 1 \| 3 \| 5)<br>`playoff_match_type` (query "GRAND_FINAL" \| "PLAYOFFS" \| "PRE_PLAYOFF")<br>`valve_ranked` (query "RANKED" \| "UNRANKED")<br>`map` (query string)<br>`stars` (query 1 \| 2 \| 3 \| 4 \| 5) | `ApiKeyAuth` | `HltvResultsResponse` |  |
| hltv | `hltv.search` | `hltv-search` | `GET /hltv/search` | `query` (query string required) | `ApiKeyAuth` | `HltvSearchResponse` |  |
| hltv | `hltv.team` | `hltv-team` | `GET /hltv/team` | `id` (query number required)<br>`slug` (query string) | `ApiKeyAuth` | `HltvTeamResponse` |  |
| hltv | `hltv.transfers` | `hltv-transfers` | `GET /hltv/transfers` | `page` (query number) | `ApiKeyAuth` | `HltvTransfersResponse` |  |
| hltv | `hltv.valveRanking` | `hltv-valve-ranking` | `GET /hltv/valve-ranking` | `date` (query string)<br>`region` (query string) | `ApiKeyAuth` | `HltvValveRankingResponse` |  |
| hltv | `hltv.valveRankingDetails` | `hltv-valve-ranking-details` | `GET /hltv/valve-ranking-details` | `date` (query string)<br>`team_id` (query number)<br>`lineup` (query string) | `ApiKeyAuth` | `HltvValveRankingDetailsResponse` |  |
