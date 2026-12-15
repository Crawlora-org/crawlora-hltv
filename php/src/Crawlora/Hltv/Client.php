<?php

declare(strict_types=1);

namespace Crawlora\Hltv;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'hltv';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 16;
    public const OPERATION_IDS = ["hltv-coach", "hltv-event", "hltv-events", "hltv-events-archive", "hltv-match", "hltv-matches", "hltv-news", "hltv-news-article", "hltv-player", "hltv-rankings", "hltv-results", "hltv-search", "hltv-team", "hltv-transfers", "hltv-valve-ranking", "hltv-valve-ranking-details"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"hltv-coach": {"bodyParam": null, "bodyRequired": false, "id": "hltv-coach", "method": "GET", "params": [{"description": "HLTV numeric coach id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2154}, {"description": "Cosmetic coach slug; HLTV resolves the coach by id", "in": "query", "name": "slug", "type": "string", "x-example": "hally"}], "path": "/hltv/coach", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-event": {"bodyParam": null, "bodyRequired": false, "id": "hltv-event", "method": "GET", "params": [{"description": "HLTV numeric event id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 8050}, {"description": "Cosmetic event slug; HLTV resolves the event by id", "in": "query", "name": "slug", "type": "string", "x-example": "pgl-masters-bucharest-2026"}], "path": "/hltv/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-events": {"bodyParam": null, "bodyRequired": false, "id": "hltv-events", "method": "GET", "params": [], "path": "/hltv/events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltv-events-archive": {"bodyParam": null, "bodyRequired": false, "id": "hltv-events-archive", "method": "GET", "params": [{"description": "First day of the window (YYYY-MM-DD); send with end_date", "in": "query", "name": "start_date", "type": "string", "x-example": "2024-01-01"}, {"description": "Last day of the window (YYYY-MM-DD); send with start_date", "in": "query", "name": "end_date", "type": "string", "x-example": "2024-12-31"}, {"collectionFormat": "multi", "description": "Event type; repeat for several (matches any)", "in": "query", "items": {"enum": ["MAJOR", "INTLLAN", "REGIONALLAN", "LOCALLAN", "ONLINE", "OTHER"], "type": "string"}, "name": "event_type", "type": "array"}, {"description": "Game: only CS16 (Counter-Strike 1.6 archive, ignores the date window) changes the list", "enum": ["CS16"], "in": "query", "name": "game_type", "type": "string"}, {"description": "Only events with or without Valve ranking", "enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"description": "Minimum prize pool in USD; send with prize_max", "in": "query", "name": "prize_min", "type": "integer", "x-example": 500000}, {"description": "Maximum prize pool in USD; send with prize_min", "in": "query", "name": "prize_max", "type": "integer", "x-example": 2000000}, {"collectionFormat": "multi", "description": "HLTV team id the event must have attending; repeat for several (matches any)", "in": "query", "items": {"type": "integer"}, "name": "team", "type": "array", "x-example": 4608}, {"description": "With two or more team ids, require every team to attend", "in": "query", "name": "require_all_teams", "type": "boolean"}, {"collectionFormat": "multi", "description": "HLTV player id the event must have attending; repeat for several (matches any)", "in": "query", "items": {"type": "integer"}, "name": "player", "type": "array", "x-example": 11893}, {"description": "With two or more player ids, require every player to attend", "in": "query", "name": "require_all_players", "type": "boolean"}, {"description": "Event offset; 0 is the newest page, 50 the next", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/hltv/events-archive", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"collectionFormat": "multi", "enum": ["MAJOR", "INTLLAN", "REGIONALLAN", "LOCALLAN", "ONLINE", "OTHER"], "in": "query", "name": "event_type", "type": "array"}, {"enum": ["CS16"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"in": "query", "name": "prize_min", "type": "integer"}, {"in": "query", "name": "prize_max", "type": "integer"}, {"collectionFormat": "multi", "in": "query", "name": "team", "type": "array"}, {"in": "query", "name": "require_all_teams", "type": "boolean"}, {"collectionFormat": "multi", "in": "query", "name": "player", "type": "array"}, {"in": "query", "name": "require_all_players", "type": "boolean"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltv-match": {"bodyParam": null, "bodyRequired": false, "id": "hltv-match", "method": "GET", "params": [{"description": "HLTV numeric match id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2399417}, {"description": "Cosmetic match slug; HLTV resolves the match by id", "in": "query", "name": "slug", "type": "string", "x-example": "furia-vs-betboom-thunderpick-world-championship-2026"}], "path": "/hltv/match", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-matches": {"bodyParam": null, "bodyRequired": false, "id": "hltv-matches", "method": "GET", "params": [], "path": "/hltv/matches", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltv-news": {"bodyParam": null, "bodyRequired": false, "id": "hltv-news", "method": "GET", "params": [], "path": "/hltv/news", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltv-news-article": {"bodyParam": null, "bodyRequired": false, "id": "hltv-news-article", "method": "GET", "params": [{"description": "HLTV numeric news article id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 45900}, {"description": "Cosmetic article slug; HLTV resolves the article by id", "in": "query", "name": "slug", "type": "string", "x-example": "furia-outlast-navi-for-beijing-playoffs"}], "path": "/hltv/news-article", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-player": {"bodyParam": null, "bodyRequired": false, "id": "hltv-player", "method": "GET", "params": [{"description": "HLTV numeric player id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2023}, {"description": "Cosmetic player slug; HLTV resolves the player by id", "in": "query", "name": "slug", "type": "string", "x-example": "fallen"}], "path": "/hltv/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-rankings": {"bodyParam": null, "bodyRequired": false, "id": "hltv-rankings", "method": "GET", "params": [{"description": "Ranking snapshot date (YYYY-MM-DD); omit for the current ranking", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-12"}, {"description": "Country or region from the ranking page's own region selector", "in": "query", "name": "country", "type": "string", "x-example": "Denmark"}], "path": "/hltv/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-results": {"bodyParam": null, "bodyRequired": false, "id": "hltv-results", "method": "GET", "params": [{"description": "Result offset; 0 is the newest page, 100 is the next page", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "HLTV event id to limit results to one tournament", "in": "query", "name": "event", "type": "integer", "x-example": 8050}, {"description": "HLTV team id to limit results to one team", "in": "query", "name": "team", "type": "integer", "x-example": 8297}, {"description": "HLTV player id to limit results to matches that player played", "in": "query", "name": "player", "type": "integer", "x-example": 11893}, {"description": "HLTV team id; with team, only matches between the two teams (head to head)", "in": "query", "name": "opponent", "type": "integer", "x-example": 6665}, {"description": "Series length: only best-of-1, best-of-3 or best-of-5 matches", "enum": [1, 3, 5], "in": "query", "name": "best_of", "type": "integer"}, {"description": "Playoff stage filter", "enum": ["GRAND_FINAL", "PLAYOFFS", "PRE_PLAYOFF"], "in": "query", "name": "playoff_match_type", "type": "string"}, {"description": "Only matches of Valve-ranked or unranked events", "enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"description": "Map slug to limit results to matches where it was played; see the response `maps` list", "in": "query", "name": "map", "type": "string", "x-example": "de_mirage"}, {"description": "Minimum star rating; one of 1, 2, 3, 4, 5", "enum": [1, 2, 3, 4, 5], "in": "query", "name": "stars", "type": "integer", "x-example": 3}], "path": "/hltv/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "event", "type": "integer"}, {"in": "query", "name": "team", "type": "integer"}, {"in": "query", "name": "player", "type": "integer"}, {"in": "query", "name": "opponent", "type": "integer"}, {"enum": ["1", "3", "5"], "in": "query", "name": "best_of", "type": "integer"}, {"enum": ["GRAND_FINAL", "PLAYOFFS", "PRE_PLAYOFF"], "in": "query", "name": "playoff_match_type", "type": "string"}, {"enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"in": "query", "name": "map", "type": "string"}, {"enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "stars", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltv-search": {"bodyParam": null, "bodyRequired": false, "id": "hltv-search", "method": "GET", "params": [{"description": "Search term, 1-100 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "furia"}], "path": "/hltv/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-team": {"bodyParam": null, "bodyRequired": false, "id": "hltv-team", "method": "GET", "params": [{"description": "HLTV numeric team id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 8297}, {"description": "Cosmetic team slug; HLTV resolves the team by id", "in": "query", "name": "slug", "type": "string", "x-example": "furia"}], "path": "/hltv/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-transfers": {"bodyParam": null, "bodyRequired": false, "id": "hltv-transfers", "method": "GET", "params": [{"description": "Feed page; 0 is the newest page", "in": "query", "name": "page", "type": "integer", "x-example": 0}], "path": "/hltv/transfers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltv-valve-ranking": {"bodyParam": null, "bodyRequired": false, "id": "hltv-valve-ranking", "method": "GET", "params": [{"description": "Ranking snapshot date (YYYY-MM-DD); omit for the current snapshot", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-31"}, {"description": "Region from the page's own selector: Europe, Americas or Asia", "in": "query", "name": "region", "type": "string", "x-example": "Europe"}], "path": "/hltv/valve-ranking", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-valve-ranking-details": {"bodyParam": null, "bodyRequired": false, "id": "hltv-valve-ranking-details", "method": "GET", "params": [{"description": "Ranking snapshot date (YYYY-MM-DD); omit for the current snapshot", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-10"}, {"description": "HLTV team id; its five-player lineup is resolved from the ranking snapshot", "in": "query", "name": "team_id", "type": "integer", "x-example": 4494}, {"description": "Five comma-separated HLTV player ids (mutually exclusive with team_id)", "in": "query", "name": "lineup", "type": "string", "x-example": "18072,18221,20312,22279,24457"}], "path": "/hltv/valve-ranking-details", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "team_id", "type": "integer"}, {"in": "query", "name": "lineup", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-hltv-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function coach(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-coach", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-event", $params, $responseType);
    }
    public function events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-events", $params, $responseType);
    }
    public function events_archive(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-events-archive", $params, $responseType);
    }
    public function match(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-match", $params, $responseType);
    }
    public function matches(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-matches", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-news", $params, $responseType);
    }
    public function news_article(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-news-article", $params, $responseType);
    }
    public function player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-player", $params, $responseType);
    }
    public function rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-rankings", $params, $responseType);
    }
    public function results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-results", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-search", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-team", $params, $responseType);
    }
    public function transfers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-transfers", $params, $responseType);
    }
    public function valve_ranking(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-valve-ranking", $params, $responseType);
    }
    public function valve_ranking_details(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("hltv-valve-ranking-details", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
