# Crawlora HLTV API client for PHP (`crawlora/hltv`)

This PHP package calls Crawlora's hosted HLTV API at `https://api.crawlora.net/api/v1`. It exposes 16 endpoints covering Counter-Strike fixtures, results, events, rankings, teams, players, coaches, transfers, and news. It does not call or scrape HLTV directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-pricing)

## Install

```sh
composer require crawlora/hltv
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Hltv\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("hltv-search", ['query' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 16 API operations.

## Supported HLTV API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-hltv/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-hltv). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-hltv/blob/main/docs/usage.md).
