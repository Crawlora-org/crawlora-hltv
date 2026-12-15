# Crawlora HLTV API client for Ruby (`crawlora-hltv`)

This Ruby gem calls Crawlora's hosted HLTV API at `https://api.crawlora.net/api/v1`. It exposes 16 endpoints covering Counter-Strike fixtures, results, events, rankings, teams, players, coaches, transfers, and news; it does not call or scrape HLTV directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-pricing)

## Install

```ruby
gem "crawlora-hltv"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/hltv"

client = Crawlora::Hltv::Client.new
result = client.request("hltv-search", JSON.parse("{\"query\": \"sample\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 16 API operations.

```ruby
client = Crawlora::Hltv::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported HLTV API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-hltv/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-hltv) for account setup, the API operation reference, and release history.
