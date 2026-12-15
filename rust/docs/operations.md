# Crawlora HLTV Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `16`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hltv | `hltv.coach` | `hltv-coach` | `GET /hltv/coach` | `id` (query i64 required)<br>`slug` (query String) | `ApiKeyAuth` | `HltvCoachResponse` |  |
| hltv | `hltv.event` | `hltv-event` | `GET /hltv/event` | `id` (query i64 required)<br>`slug` (query String) | `ApiKeyAuth` | `HltvEventResponse` |  |
| hltv | `hltv.events` | `hltv-events` | `GET /hltv/events` | none | `ApiKeyAuth` | `HltvEventsResponse` |  |
| hltv | `hltv.events_archive` | `hltv-events-archive` | `GET /hltv/events-archive` | `start_date` (query String)<br>`end_date` (query String)<br>`event_type` (query Vec<String> enum{MAJOR, INTLLAN, REGIONALLAN, LOCALLAN, ONLINE, OTHER})<br>`game_type` (query String enum{CS16})<br>`valve_ranked` (query String enum{RANKED, UNRANKED})<br>`prize_min` (query i64)<br>`prize_max` (query i64)<br>`team` (query Vec<i64>)<br>`require_all_teams` (query bool)<br>`player` (query Vec<i64>)<br>`require_all_players` (query bool)<br>`offset` (query i64) | `ApiKeyAuth` | `HltvEventsArchiveResponse` |  |
| hltv | `hltv.match_` | `hltv-match` | `GET /hltv/match` | `id` (query i64 required)<br>`slug` (query String) | `ApiKeyAuth` | `HltvMatchResponse` |  |
| hltv | `hltv.matches` | `hltv-matches` | `GET /hltv/matches` | none | `ApiKeyAuth` | `HltvMatchesResponse` |  |
| hltv | `hltv.news` | `hltv-news` | `GET /hltv/news` | none | `ApiKeyAuth` | `HltvNewsResponse` |  |
| hltv | `hltv.news_article` | `hltv-news-article` | `GET /hltv/news-article` | `id` (query i64 required)<br>`slug` (query String) | `ApiKeyAuth` | `HltvNewsArticleResponse` |  |
| hltv | `hltv.player` | `hltv-player` | `GET /hltv/player` | `id` (query i64 required)<br>`slug` (query String) | `ApiKeyAuth` | `HltvPlayerResponse` |  |
| hltv | `hltv.rankings` | `hltv-rankings` | `GET /hltv/rankings` | `date` (query String)<br>`country` (query String) | `ApiKeyAuth` | `HltvRankingsResponse` |  |
| hltv | `hltv.results` | `hltv-results` | `GET /hltv/results` | `offset` (query i64)<br>`event` (query i64)<br>`team` (query i64)<br>`player` (query i64)<br>`opponent` (query i64)<br>`best_of` (query String enum{1, 3, 5})<br>`playoff_match_type` (query String enum{GRAND_FINAL, PLAYOFFS, PRE_PLAYOFF})<br>`valve_ranked` (query String enum{RANKED, UNRANKED})<br>`map` (query String)<br>`stars` (query String enum{1, 2, 3, 4, 5}) | `ApiKeyAuth` | `HltvResultsResponse` |  |
| hltv | `hltv.search` | `hltv-search` | `GET /hltv/search` | `query` (query String required) | `ApiKeyAuth` | `HltvSearchResponse` |  |
| hltv | `hltv.team` | `hltv-team` | `GET /hltv/team` | `id` (query i64 required)<br>`slug` (query String) | `ApiKeyAuth` | `HltvTeamResponse` |  |
| hltv | `hltv.transfers` | `hltv-transfers` | `GET /hltv/transfers` | `page` (query i64) | `ApiKeyAuth` | `HltvTransfersResponse` |  |
| hltv | `hltv.valve_ranking` | `hltv-valve-ranking` | `GET /hltv/valve-ranking` | `date` (query String)<br>`region` (query String) | `ApiKeyAuth` | `HltvValveRankingResponse` |  |
| hltv | `hltv.valve_ranking_details` | `hltv-valve-ranking-details` | `GET /hltv/valve-ranking-details` | `date` (query String)<br>`team_id` (query i64)<br>`lineup` (query String) | `ApiKeyAuth` | `HltvValveRankingDetailsResponse` |  |
