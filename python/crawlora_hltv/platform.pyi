from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelHltvValveRankingDetailsResponseDoc = TypedDict('ModelHltvValveRankingDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvValveRankingDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvValveRankingDetailsResponse = TypedDict('ModelHltvValveRankingDetailsResponse', {
    'categories': NotRequired[list[ModelHltvValveRankingDetailCategory]],
    'date': NotRequired[str],
    'lineup': NotRequired[list[ModelHltvPlayerRef]],
    'points': NotRequired[int],
    'position': NotRequired[int],
    'region': NotRequired[str],
    'tables': NotRequired[list[ModelHltvValveRankingDetailTable]],
    'team': NotRequired[ModelHltvTeamRef],
}, total=False)

ModelHltvTeamRef = TypedDict('ModelHltvTeamRef', {
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelHltvValveRankingDetailTable = TypedDict('ModelHltvValveRankingDetailTable', {
    'headers': NotRequired[list[str]],
    'id': NotRequired[str],
    'rows': NotRequired[list[list[str]]],
    'title': NotRequired[str],
}, total=False)

ModelHltvPlayerRef = TypedDict('ModelHltvPlayerRef', {
    'id': NotRequired[int],
    'nickname': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvValveRankingDetailCategory = TypedDict('ModelHltvValveRankingDetailCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'points': NotRequired[int],
}, total=False)

ModelHltvValveRankingsResponseDoc = TypedDict('ModelHltvValveRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvValveRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvValveRankingsResponse = TypedDict('ModelHltvValveRankingsResponse', {
    'date': NotRequired[str],
    'entries': NotRequired[list[ModelHltvValveRankingEntry]],
    'region': NotRequired[str],
    'regions': NotRequired[list[str]],
}, total=False)

ModelHltvValveRankingEntry = TypedDict('ModelHltvValveRankingEntry', {
    'players': NotRequired[list[ModelHltvRankingPlayer]],
    'points': NotRequired[int],
    'rank': NotRequired[int],
    'region': NotRequired[str],
    'team': NotRequired[ModelHltvTeamRef],
}, total=False)

ModelHltvRankingPlayer = TypedDict('ModelHltvRankingPlayer', {
    'id': NotRequired[int],
    'nickname': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvTransfersResponseDoc = TypedDict('ModelHltvTransfersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvTransfersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvTransfersResponse = TypedDict('ModelHltvTransfersResponse', {
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'transfers': NotRequired[list[ModelHltvTransfer]],
}, total=False)

ModelHltvTransfer = TypedDict('ModelHltvTransfer', {
    'date': NotRequired[str],
    'description': NotRequired[str],
    'from': NotRequired[ModelHltvTransferTeam],
    'player': NotRequired[ModelHltvPlayerRef],
    'to': NotRequired[ModelHltvTransferTeam],
}, total=False)

ModelHltvTransferTeam = TypedDict('ModelHltvTransferTeam', {
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'no_team': NotRequired[bool],
    'status': NotRequired[str],
}, total=False)

ModelHltvTeamResponseDoc = TypedDict('ModelHltvTeamResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvTeamResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvTeamResponse = TypedDict('ModelHltvTeamResponse', {
    'country': NotRequired[str],
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'rankings': NotRequired[list[ModelHltvTeamRanking]],
    'recent_results': NotRequired[list[ModelHltvTeamMatch]],
    'roster': NotRequired[list[ModelHltvRosterMember]],
    'stats': NotRequired[ModelHltvTeamStatsSummary],
    'upcoming_matches': NotRequired[list[ModelHltvTeamUpcomingMatch]],
    'url': NotRequired[str],
}, total=False)

ModelHltvTeamUpcomingMatch = TypedDict('ModelHltvTeamUpcomingMatch', {
    'event': NotRequired[ModelHltvEventRef],
    'match_id': NotRequired[int],
    'starts_at': NotRequired[str],
    'teams': NotRequired[list[ModelHltvTeamRef]],
    'url': NotRequired[str],
}, total=False)

ModelHltvEventRef = TypedDict('ModelHltvEventRef', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvTeamStatsSummary = TypedDict('ModelHltvTeamStatsSummary', {
    'timespan': NotRequired[str],
    'win_rate': NotRequired[str],
    'win_streak': NotRequired[int],
}, total=False)

ModelHltvRosterMember = TypedDict('ModelHltvRosterMember', {
    'id': NotRequired[int],
    'nickname': NotRequired[str],
    'real_name': NotRequired[str],
    'role': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvTeamMatch = TypedDict('ModelHltvTeamMatch', {
    'date': NotRequired[str],
    'event': NotRequired[ModelHltvEventRef],
    'match_id': NotRequired[int],
    'score': NotRequired[list[int]],
    'teams': NotRequired[list[ModelHltvTeamRef]],
    'url': NotRequired[str],
    'winner': NotRequired[int],
}, total=False)

ModelHltvTeamRanking = TypedDict('ModelHltvTeamRanking', {
    'name': NotRequired[str],
    'rank': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

ModelHltvSearchResponseDoc = TypedDict('ModelHltvSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvSearchResponse = TypedDict('ModelHltvSearchResponse', {
    'count': NotRequired[int],
    'groups': NotRequired[list[ModelHltvSearchGroup]],
    'query': NotRequired[str],
}, total=False)

ModelHltvSearchGroup = TypedDict('ModelHltvSearchGroup', {
    'items': NotRequired[list[ModelHltvSearchItem]],
    'name': NotRequired[str],
}, total=False)

ModelHltvSearchItem = TypedDict('ModelHltvSearchItem', {
    'author': NotRequired[str],
    'author_url': NotRequired[str],
    'country': NotRequired[str],
    'date': NotRequired[str],
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvResultsResponseDoc = TypedDict('ModelHltvResultsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvResultsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvResultsResponse = TypedDict('ModelHltvResultsResponse', {
    'best_of': NotRequired[int],
    'map': NotRequired[str],
    'maps': NotRequired[list[str]],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'opponent': NotRequired[int],
    'per_page': NotRequired[int],
    'player': NotRequired[int],
    'playoff_match_type': NotRequired[str],
    'results': NotRequired[list[ModelHltvResult]],
    'stars': NotRequired[int],
    'team': NotRequired[int],
    'total': NotRequired[int],
    'valve_ranked': NotRequired[str],
}, total=False)

ModelHltvResult = TypedDict('ModelHltvResult', {
    'date': NotRequired[str],
    'event': NotRequired[ModelHltvEventRef],
    'format': NotRequired[str],
    'match_id': NotRequired[int],
    'score': NotRequired[list[int]],
    'stars': NotRequired[int],
    'teams': NotRequired[list[ModelHltvTeamRef]],
    'url': NotRequired[str],
    'winner': NotRequired[int],
}, total=False)

ModelHltvRankingsResponseDoc = TypedDict('ModelHltvRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvRankingsResponse = TypedDict('ModelHltvRankingsResponse', {
    'countries': NotRequired[list[str]],
    'country': NotRequired[str],
    'date': NotRequired[str],
    'entries': NotRequired[list[ModelHltvRankingEntry]],
}, total=False)

ModelHltvRankingEntry = TypedDict('ModelHltvRankingEntry', {
    'change': NotRequired[str],
    'players': NotRequired[list[ModelHltvRankingPlayer]],
    'points': NotRequired[int],
    'rank': NotRequired[int],
    'team': NotRequired[ModelHltvTeamRef],
}, total=False)

ModelHltvPlayerResponseDoc = TypedDict('ModelHltvPlayerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvPlayerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvPlayerResponse = TypedDict('ModelHltvPlayerResponse', {
    'age': NotRequired[str],
    'country': NotRequired[str],
    'date_of_birth': NotRequired[str],
    'id': NotRequired[int],
    'nickname': NotRequired[str],
    'real_name': NotRequired[str],
    'recent_matches': NotRequired[list[ModelHltvPlayerMatch]],
    'role_stats': NotRequired[list[ModelHltvPlayerRoleStat]],
    'team': NotRequired[ModelHltvTeamRef],
    'upcoming_matches': NotRequired[list[ModelHltvPlayerMatch]],
    'url': NotRequired[str],
}, total=False)

ModelHltvPlayerMatch = TypedDict('ModelHltvPlayerMatch', {
    'event': NotRequired[str],
    'match_id': NotRequired[int],
    'opponent': NotRequired[str],
    'result': NotRequired[str],
    'score': NotRequired[list[int]],
    'starts_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvPlayerRoleStat = TypedDict('ModelHltvPlayerRoleStat', {
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHltvNewsArticleResponseDoc = TypedDict('ModelHltvNewsArticleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvNewsArticleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvNewsArticleResponse = TypedDict('ModelHltvNewsArticleResponse', {
    'authors': NotRequired[list[ModelHltvNewsAuthor]],
    'blocks': NotRequired[list[ModelHltvNewsBlock]],
    'comment_count': NotRequired[int],
    'comment_thread_id': NotRequired[int],
    'comments': NotRequired[list[ModelHltvNewsComment]],
    'event': NotRequired[ModelHltvEventRef],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'match_results': NotRequired[list[ModelHltvNewsMatchResult]],
    'players': NotRequired[list[ModelHltvPlayerRef]],
    'published_at': NotRequired[str],
    'related_matches': NotRequired[list[ModelHltvNewsRelatedMatch]],
    'slug': NotRequired[str],
    'summary': NotRequired[str],
    'teams': NotRequired[list[ModelHltvTeamRef]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsRelatedMatch = TypedDict('ModelHltvNewsRelatedMatch', {
    'event': NotRequired[ModelHltvEventRef],
    'match_id': NotRequired[int],
    'starts_at': NotRequired[str],
    'teams': NotRequired[list[ModelHltvTeamRef]],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsMatchResult = TypedDict('ModelHltvNewsMatchResult', {
    'date': NotRequired[str],
    'event': NotRequired[ModelHltvEventRef],
    'format': NotRequired[str],
    'maps': NotRequired[list[ModelHltvNewsMatchResultMap]],
    'match_id': NotRequired[int],
    'stats': NotRequired[list[ModelHltvNewsStatsTable]],
    'teams': NotRequired[list[ModelHltvNewsMatchResultTeam]],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsMatchResultTeam = TypedDict('ModelHltvNewsMatchResultTeam', {
    'country': NotRequired[str],
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'score': NotRequired[int],
    'url': NotRequired[str],
    'won': NotRequired[bool],
}, total=False)

ModelHltvNewsStatsTable = TypedDict('ModelHltvNewsStatsTable', {
    'rating_label': NotRequired[str],
    'rows': NotRequired[list[ModelHltvNewsStatsRow]],
    'team': NotRequired[ModelHltvTeamRef],
}, total=False)

ModelHltvNewsStatsRow = TypedDict('ModelHltvNewsStatsRow', {
    'adr': NotRequired[str],
    'country': NotRequired[str],
    'deaths': NotRequired[int],
    'kast': NotRequired[str],
    'kd': NotRequired[str],
    'kills': NotRequired[int],
    'name': NotRequired[str],
    'nickname': NotRequired[str],
    'player_id': NotRequired[int],
    'rating': NotRequired[str],
    'swing': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsMatchResultMap = TypedDict('ModelHltvNewsMatchResultMap', {
    'map_stats_id': NotRequired[int],
    'name': NotRequired[str],
    'score': NotRequired[list[int]],
    'stats_url': NotRequired[str],
    'winner': NotRequired[int],
}, total=False)

ModelHltvNewsComment = TypedDict('ModelHltvNewsComment', {
    'author': NotRequired[str],
    'author_id': NotRequired[int],
    'author_url': NotRequired[str],
    'country': NotRequired[str],
    'edited': NotRequired[bool],
    'fan_of': NotRequired[ModelHltvNewsCommentFan],
    'id': NotRequired[int],
    'number': NotRequired[int],
    'parent_id': NotRequired[int],
    'posted_at': NotRequired[str],
    'text': NotRequired[str],
    'votes': NotRequired[int],
}, total=False)

ModelHltvNewsCommentFan = TypedDict('ModelHltvNewsCommentFan', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsBlock = TypedDict('ModelHltvNewsBlock', {
    'caption': NotRequired[str],
    'items': NotRequired[list[str]],
    'links': NotRequired[list[ModelHltvNewsLink]],
    'text': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsLink = TypedDict('ModelHltvNewsLink', {
    'id': NotRequired[int],
    'text': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsAuthor = TypedDict('ModelHltvNewsAuthor', {
    'id': NotRequired[int],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvNewsFeedResponseDoc = TypedDict('ModelHltvNewsFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvNewsFeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvNewsFeedResponse = TypedDict('ModelHltvNewsFeedResponse', {
    'count': NotRequired[int],
    'description': NotRequired[str],
    'feed_url': NotRequired[str],
    'image_url': NotRequired[str],
    'items': NotRequired[list[ModelHltvNewsFeedItem]],
    'language': NotRequired[str],
    'link': NotRequired[str],
    'title': NotRequired[str],
    'ttl_minutes': NotRequired[int],
}, total=False)

ModelHltvNewsFeedItem = TypedDict('ModelHltvNewsFeedItem', {
    'description': NotRequired[str],
    'guid': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'published_at': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvMatchesResponseDoc = TypedDict('ModelHltvMatchesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvMatchesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvMatchesResponse = TypedDict('ModelHltvMatchesResponse', {
    'count': NotRequired[int],
    'matches': NotRequired[list[ModelHltvMatch]],
}, total=False)

ModelHltvMatch = TypedDict('ModelHltvMatch', {
    'event': NotRequired[ModelHltvEventRef],
    'format': NotRequired[str],
    'id': NotRequired[int],
    'lan': NotRequired[bool],
    'region': NotRequired[str],
    'stage': NotRequired[str],
    'stars': NotRequired[int],
    'starts_at': NotRequired[str],
    'status': NotRequired[str],
    'teams': NotRequired[list[ModelHltvTeamRef]],
    'url': NotRequired[str],
}, total=False)

ModelHltvMatchResponseDoc = TypedDict('ModelHltvMatchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvMatchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvMatchResponse = TypedDict('ModelHltvMatchResponse', {
    'date': NotRequired[str],
    'event': NotRequired[ModelHltvEventRef],
    'format': NotRequired[str],
    'id': NotRequired[int],
    'lan': NotRequired[bool],
    'lineups': NotRequired[list[ModelHltvMatchLineup]],
    'map_stats': NotRequired[list[ModelHltvMatchMapStats]],
    'maps': NotRequired[list[ModelHltvMatchMap]],
    'stage': NotRequired[str],
    'stats': NotRequired[list[ModelHltvMatchStatsRow]],
    'status': NotRequired[str],
    'teams': NotRequired[list[ModelHltvMatchTeam]],
    'url': NotRequired[str],
    'veto': NotRequired[list[ModelHltvVetoEntry]],
}, total=False)

ModelHltvVetoEntry = TypedDict('ModelHltvVetoEntry', {
    'action': NotRequired[str],
    'map': NotRequired[str],
    'order': NotRequired[int],
    'team': NotRequired[str],
}, total=False)

ModelHltvMatchTeam = TypedDict('ModelHltvMatchTeam', {
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'score': NotRequired[int],
}, total=False)

ModelHltvMatchStatsRow = TypedDict('ModelHltvMatchStatsRow', {
    'adr': NotRequired[float],
    'deaths': NotRequired[int],
    'kast': NotRequired[str],
    'kd_diff': NotRequired[int],
    'kills': NotRequired[int],
    'nickname': NotRequired[str],
    'player_id': NotRequired[int],
    'rating': NotRequired[float],
    'swing': NotRequired[str],
    'team': NotRequired[str],
}, total=False)

ModelHltvMatchMap = TypedDict('ModelHltvMatchMap', {
    'halves': NotRequired[list[list[int]]],
    'name': NotRequired[str],
    'picked_by': NotRequired[int],
    'played': NotRequired[bool],
    'score': NotRequired[list[int]],
    'stats_id': NotRequired[int],
    'stats_url': NotRequired[str],
    'winner': NotRequired[int],
}, total=False)

ModelHltvMatchMapStats = TypedDict('ModelHltvMatchMapStats', {
    'map_name': NotRequired[str],
    'rows': NotRequired[list[ModelHltvMatchStatsRow]],
    'stats_id': NotRequired[int],
}, total=False)

ModelHltvMatchLineup = TypedDict('ModelHltvMatchLineup', {
    'players': NotRequired[list[ModelHltvLineupPlayer]],
    'team': NotRequired[ModelHltvTeamRef],
}, total=False)

ModelHltvLineupPlayer = TypedDict('ModelHltvLineupPlayer', {
    'id': NotRequired[int],
    'nickname': NotRequired[str],
    'real_name': NotRequired[str],
    'role': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvEventsArchiveResponseDoc = TypedDict('ModelHltvEventsArchiveResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvEventsArchiveResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvEventsArchiveResponse = TypedDict('ModelHltvEventsArchiveResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelHltvEvent]],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'per_page': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelHltvEvent = TypedDict('ModelHltvEvent', {
    'end_date': NotRequired[str],
    'id': NotRequired[int],
    'location': NotRequired[str],
    'logo_url': NotRequired[str],
    'month': NotRequired[str],
    'name': NotRequired[str],
    'place': NotRequired[str],
    'prize_pool': NotRequired[str],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
    'team_count': NotRequired[int],
    'teams': NotRequired[list[ModelHltvTeamRef]],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelHltvEventsResponseDoc = TypedDict('ModelHltvEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvEventsResponse = TypedDict('ModelHltvEventsResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelHltvEvent]],
}, total=False)

ModelHltvEventResponseDoc = TypedDict('ModelHltvEventResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvEventResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvEventResponse = TypedDict('ModelHltvEventResponse', {
    'end_date': NotRequired[str],
    'id': NotRequired[int],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'placements': NotRequired[list[ModelHltvEventPlacement]],
    'prize_pool': NotRequired[str],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
    'team_count': NotRequired[int],
    'teams': NotRequired[list[ModelHltvEventTeam]],
    'url': NotRequired[str],
}, total=False)

ModelHltvEventTeam = TypedDict('ModelHltvEventTeam', {
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'vrs_rank': NotRequired[str],
    'world_rank': NotRequired[str],
}, total=False)

ModelHltvEventPlacement = TypedDict('ModelHltvEventPlacement', {
    'placement': NotRequired[str],
    'prize': NotRequired[str],
    'team': NotRequired[ModelHltvTeamRef],
}, total=False)

ModelHltvCoachResponseDoc = TypedDict('ModelHltvCoachResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelHltvCoachResponse],
    'msg': NotRequired[str],
}, total=False)

ModelHltvCoachResponse = TypedDict('ModelHltvCoachResponse', {
    'achievements': NotRequired[list[ModelHltvCoachAchievement]],
    'age': NotRequired[str],
    'coached_teams': NotRequired[list[ModelHltvCoachTeam]],
    'country': NotRequired[str],
    'date_of_birth': NotRequired[str],
    'id': NotRequired[int],
    'nickname': NotRequired[str],
    'prize_money': NotRequired[str],
    'real_name': NotRequired[str],
    'recent_results': NotRequired[list[ModelHltvTeamMatch]],
    'role': NotRequired[str],
    'stats': NotRequired[list[ModelHltvCoachStat]],
    'team': NotRequired[ModelHltvTeamRef],
    'trophies': NotRequired[list[ModelHltvEventRef]],
    'upcoming_matches': NotRequired[list[ModelHltvTeamUpcomingMatch]],
    'url': NotRequired[str],
}, total=False)

ModelHltvCoachStat = TypedDict('ModelHltvCoachStat', {
    'basis': NotRequired[str],
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelHltvCoachTeam = TypedDict('ModelHltvCoachTeam', {
    'current': NotRequired[bool],
    'from': NotRequired[str],
    'team': NotRequired[ModelHltvTeamRef],
    'to': NotRequired[str],
    'trophies': NotRequired[list[ModelHltvEventRef]],
}, total=False)

ModelHltvCoachAchievement = TypedDict('ModelHltvCoachAchievement', {
    'event': NotRequired[ModelHltvEventRef],
    'placement': NotRequired[str],
    'team': NotRequired[ModelHltvTeamRef],
}, total=False)

HltvCoachResponse = ModelHltvCoachResponseDoc
HltvCoachParams = TypedDict('HltvCoachParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvEventResponse = ModelHltvEventResponseDoc
HltvEventParams = TypedDict('HltvEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvEventsResponse = ModelHltvEventsResponseDoc
HltvEventsParams = TypedDict('HltvEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HltvEventsArchiveResponse = ModelHltvEventsArchiveResponseDoc
HltvEventsArchiveParams = TypedDict('HltvEventsArchiveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'event_type': NotRequired[list[Literal['MAJOR', 'INTLLAN', 'REGIONALLAN', 'LOCALLAN', 'ONLINE', 'OTHER']]],
    'game_type': NotRequired[Literal['CS16']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'prize_min': NotRequired[int],
    'prize_max': NotRequired[int],
    'team': NotRequired[list[int]],
    'require_all_teams': NotRequired[bool],
    'player': NotRequired[list[int]],
    'require_all_players': NotRequired[bool],
    'offset': NotRequired[int],
}, total=False)

HltvMatchResponse = ModelHltvMatchResponseDoc
HltvMatchParams = TypedDict('HltvMatchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvMatchesResponse = ModelHltvMatchesResponseDoc
HltvMatchesParams = TypedDict('HltvMatchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HltvNewsResponse = ModelHltvNewsFeedResponseDoc
HltvNewsParams = TypedDict('HltvNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

HltvNewsArticleResponse = ModelHltvNewsArticleResponseDoc
HltvNewsArticleParams = TypedDict('HltvNewsArticleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvPlayerResponse = ModelHltvPlayerResponseDoc
HltvPlayerParams = TypedDict('HltvPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvRankingsResponse = ModelHltvRankingsResponseDoc
HltvRankingsParams = TypedDict('HltvRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

HltvResultsResponse = ModelHltvResultsResponseDoc
HltvResultsParams = TypedDict('HltvResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'offset': NotRequired[int],
    'event': NotRequired[int],
    'team': NotRequired[int],
    'player': NotRequired[int],
    'opponent': NotRequired[int],
    'best_of': NotRequired[Literal[1, 3, 5]],
    'playoff_match_type': NotRequired[Literal['GRAND_FINAL', 'PLAYOFFS', 'PRE_PLAYOFF']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'map': NotRequired[str],
    'stars': NotRequired[Literal[1, 2, 3, 4, 5]],
}, total=False)

HltvSearchResponse = ModelHltvSearchResponseDoc
HltvSearchParams = TypedDict('HltvSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

HltvTeamResponse = ModelHltvTeamResponseDoc
HltvTeamParams = TypedDict('HltvTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvTransfersResponse = ModelHltvTransfersResponseDoc
HltvTransfersParams = TypedDict('HltvTransfersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
}, total=False)

HltvValveRankingResponse = ModelHltvValveRankingsResponseDoc
HltvValveRankingParams = TypedDict('HltvValveRankingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HltvValveRankingDetailsResponse = ModelHltvValveRankingDetailsResponseDoc
HltvValveRankingDetailsParams = TypedDict('HltvValveRankingDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
    'team_id': NotRequired[int],
    'lineup': NotRequired[str],
}, total=False)

class HltvGroup:
    @overload
    def coach(self, **params: Unpack[HltvCoachStreamParams]) -> BinaryIO: ...
    @overload
    def coach(self, **params: Unpack[HltvCoachTextResponseParams]) -> str: ...
    @overload
    def coach(self, **params: Unpack[HltvCoachDefaultParams]) -> HltvCoachResponse: ...
    @overload
    def event(self, **params: Unpack[HltvEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[HltvEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[HltvEventDefaultParams]) -> HltvEventResponse: ...
    @overload
    def events(self, **params: Unpack[HltvEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[HltvEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[HltvEventsDefaultParams]) -> HltvEventsResponse: ...
    @overload
    def events_archive(self, **params: Unpack[HltvEventsArchiveStreamParams]) -> BinaryIO: ...
    @overload
    def events_archive(self, **params: Unpack[HltvEventsArchiveTextResponseParams]) -> str: ...
    @overload
    def events_archive(self, **params: Unpack[HltvEventsArchiveDefaultParams]) -> HltvEventsArchiveResponse: ...
    @overload
    def match(self, **params: Unpack[HltvMatchStreamParams]) -> BinaryIO: ...
    @overload
    def match(self, **params: Unpack[HltvMatchTextResponseParams]) -> str: ...
    @overload
    def match(self, **params: Unpack[HltvMatchDefaultParams]) -> HltvMatchResponse: ...
    @overload
    def matches(self, **params: Unpack[HltvMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def matches(self, **params: Unpack[HltvMatchesTextResponseParams]) -> str: ...
    @overload
    def matches(self, **params: Unpack[HltvMatchesDefaultParams]) -> HltvMatchesResponse: ...
    @overload
    def news(self, **params: Unpack[HltvNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[HltvNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[HltvNewsDefaultParams]) -> HltvNewsResponse: ...
    @overload
    def news_article(self, **params: Unpack[HltvNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    def news_article(self, **params: Unpack[HltvNewsArticleTextResponseParams]) -> str: ...
    @overload
    def news_article(self, **params: Unpack[HltvNewsArticleDefaultParams]) -> HltvNewsArticleResponse: ...
    @overload
    def player(self, **params: Unpack[HltvPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[HltvPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[HltvPlayerDefaultParams]) -> HltvPlayerResponse: ...
    @overload
    def rankings(self, **params: Unpack[HltvRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[HltvRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[HltvRankingsDefaultParams]) -> HltvRankingsResponse: ...
    @overload
    def results(self, **params: Unpack[HltvResultsStreamParams]) -> BinaryIO: ...
    @overload
    def results(self, **params: Unpack[HltvResultsTextResponseParams]) -> str: ...
    @overload
    def results(self, **params: Unpack[HltvResultsDefaultParams]) -> HltvResultsResponse: ...
    @overload
    def search(self, **params: Unpack[HltvSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[HltvSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[HltvSearchDefaultParams]) -> HltvSearchResponse: ...
    @overload
    def team(self, **params: Unpack[HltvTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[HltvTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[HltvTeamDefaultParams]) -> HltvTeamResponse: ...
    @overload
    def transfers(self, **params: Unpack[HltvTransfersStreamParams]) -> BinaryIO: ...
    @overload
    def transfers(self, **params: Unpack[HltvTransfersTextResponseParams]) -> str: ...
    @overload
    def transfers(self, **params: Unpack[HltvTransfersDefaultParams]) -> HltvTransfersResponse: ...
    @overload
    def valve_ranking(self, **params: Unpack[HltvValveRankingStreamParams]) -> BinaryIO: ...
    @overload
    def valve_ranking(self, **params: Unpack[HltvValveRankingTextResponseParams]) -> str: ...
    @overload
    def valve_ranking(self, **params: Unpack[HltvValveRankingDefaultParams]) -> HltvValveRankingResponse: ...
    @overload
    def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsTextResponseParams]) -> str: ...
    @overload
    def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsDefaultParams]) -> HltvValveRankingDetailsResponse: ...

OperationId = Literal[
    'hltv-coach',
    'hltv-event',
    'hltv-events',
    'hltv-events-archive',
    'hltv-match',
    'hltv-matches',
    'hltv-news',
    'hltv-news-article',
    'hltv-player',
    'hltv-rankings',
    'hltv-results',
    'hltv-search',
    'hltv-team',
    'hltv-transfers',
    'hltv-valve-ranking',
    'hltv-valve-ranking-details',
]

class CrawloraClient:
    hltv: HltvGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-coach'],
        params: HltvCoachParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvCoachResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-event'],
        params: HltvEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-events'],
        params: HltvEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-events-archive'],
        params: HltvEventsArchiveParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvEventsArchiveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-match'],
        params: HltvMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvMatchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-matches'],
        params: HltvMatchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvMatchesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-news'],
        params: HltvNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-news-article'],
        params: HltvNewsArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvNewsArticleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-player'],
        params: HltvPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-rankings'],
        params: HltvRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-results'],
        params: HltvResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-search'],
        params: HltvSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-team'],
        params: HltvTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-transfers'],
        params: HltvTransfersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvTransfersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-valve-ranking'],
        params: HltvValveRankingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvValveRankingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['hltv-valve-ranking-details'],
        params: HltvValveRankingDetailsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvValveRankingDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-coach'],
        params: HltvCoachParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvCoachResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-event'],
        params: HltvEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-events'],
        params: HltvEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-events-archive'],
        params: HltvEventsArchiveParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvEventsArchiveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-match'],
        params: HltvMatchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvMatchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-matches'],
        params: HltvMatchesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvMatchesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-news'],
        params: HltvNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-news-article'],
        params: HltvNewsArticleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvNewsArticleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-player'],
        params: HltvPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-rankings'],
        params: HltvRankingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-results'],
        params: HltvResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-search'],
        params: HltvSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-team'],
        params: HltvTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-transfers'],
        params: HltvTransfersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvTransfersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-valve-ranking'],
        params: HltvValveRankingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvValveRankingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['hltv-valve-ranking-details'],
        params: HltvValveRankingDetailsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> HltvValveRankingDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class HLTVClient(CrawloraClient):
    def __enter__(self) -> HLTVClient: ...
    @overload
    def coach(self, **params: Unpack[HltvCoachStreamParams]) -> BinaryIO: ...
    @overload
    def coach(self, **params: Unpack[HltvCoachTextResponseParams]) -> str: ...
    @overload
    def coach(self, **params: Unpack[HltvCoachDefaultParams]) -> HltvCoachResponse: ...
    @overload
    def event(self, **params: Unpack[HltvEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[HltvEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[HltvEventDefaultParams]) -> HltvEventResponse: ...
    @overload
    def events(self, **params: Unpack[HltvEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[HltvEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[HltvEventsDefaultParams]) -> HltvEventsResponse: ...
    @overload
    def events_archive(self, **params: Unpack[HltvEventsArchiveStreamParams]) -> BinaryIO: ...
    @overload
    def events_archive(self, **params: Unpack[HltvEventsArchiveTextResponseParams]) -> str: ...
    @overload
    def events_archive(self, **params: Unpack[HltvEventsArchiveDefaultParams]) -> HltvEventsArchiveResponse: ...
    @overload
    def match(self, **params: Unpack[HltvMatchStreamParams]) -> BinaryIO: ...
    @overload
    def match(self, **params: Unpack[HltvMatchTextResponseParams]) -> str: ...
    @overload
    def match(self, **params: Unpack[HltvMatchDefaultParams]) -> HltvMatchResponse: ...
    @overload
    def matches(self, **params: Unpack[HltvMatchesStreamParams]) -> BinaryIO: ...
    @overload
    def matches(self, **params: Unpack[HltvMatchesTextResponseParams]) -> str: ...
    @overload
    def matches(self, **params: Unpack[HltvMatchesDefaultParams]) -> HltvMatchesResponse: ...
    @overload
    def news(self, **params: Unpack[HltvNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[HltvNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[HltvNewsDefaultParams]) -> HltvNewsResponse: ...
    @overload
    def news_article(self, **params: Unpack[HltvNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    def news_article(self, **params: Unpack[HltvNewsArticleTextResponseParams]) -> str: ...
    @overload
    def news_article(self, **params: Unpack[HltvNewsArticleDefaultParams]) -> HltvNewsArticleResponse: ...
    @overload
    def player(self, **params: Unpack[HltvPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[HltvPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[HltvPlayerDefaultParams]) -> HltvPlayerResponse: ...
    @overload
    def rankings(self, **params: Unpack[HltvRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def rankings(self, **params: Unpack[HltvRankingsTextResponseParams]) -> str: ...
    @overload
    def rankings(self, **params: Unpack[HltvRankingsDefaultParams]) -> HltvRankingsResponse: ...
    @overload
    def results(self, **params: Unpack[HltvResultsStreamParams]) -> BinaryIO: ...
    @overload
    def results(self, **params: Unpack[HltvResultsTextResponseParams]) -> str: ...
    @overload
    def results(self, **params: Unpack[HltvResultsDefaultParams]) -> HltvResultsResponse: ...
    @overload
    def search(self, **params: Unpack[HltvSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[HltvSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[HltvSearchDefaultParams]) -> HltvSearchResponse: ...
    @overload
    def team(self, **params: Unpack[HltvTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[HltvTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[HltvTeamDefaultParams]) -> HltvTeamResponse: ...
    @overload
    def transfers(self, **params: Unpack[HltvTransfersStreamParams]) -> BinaryIO: ...
    @overload
    def transfers(self, **params: Unpack[HltvTransfersTextResponseParams]) -> str: ...
    @overload
    def transfers(self, **params: Unpack[HltvTransfersDefaultParams]) -> HltvTransfersResponse: ...
    @overload
    def valve_ranking(self, **params: Unpack[HltvValveRankingStreamParams]) -> BinaryIO: ...
    @overload
    def valve_ranking(self, **params: Unpack[HltvValveRankingTextResponseParams]) -> str: ...
    @overload
    def valve_ranking(self, **params: Unpack[HltvValveRankingDefaultParams]) -> HltvValveRankingResponse: ...
    @overload
    def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsTextResponseParams]) -> str: ...
    @overload
    def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsDefaultParams]) -> HltvValveRankingDetailsResponse: ...

class AsyncHLTVClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncHLTVClient: ...
    hltv: _AsyncHltvGroup
    @overload
    async def coach(self, **params: Unpack[HltvCoachStreamParams]) -> BinaryIO: ...
    @overload
    async def coach(self, **params: Unpack[HltvCoachTextResponseParams]) -> str: ...
    @overload
    async def coach(self, **params: Unpack[HltvCoachDefaultParams]) -> HltvCoachResponse: ...
    @overload
    async def event(self, **params: Unpack[HltvEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[HltvEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[HltvEventDefaultParams]) -> HltvEventResponse: ...
    @overload
    async def events(self, **params: Unpack[HltvEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[HltvEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[HltvEventsDefaultParams]) -> HltvEventsResponse: ...
    @overload
    async def events_archive(self, **params: Unpack[HltvEventsArchiveStreamParams]) -> BinaryIO: ...
    @overload
    async def events_archive(self, **params: Unpack[HltvEventsArchiveTextResponseParams]) -> str: ...
    @overload
    async def events_archive(self, **params: Unpack[HltvEventsArchiveDefaultParams]) -> HltvEventsArchiveResponse: ...
    @overload
    async def match(self, **params: Unpack[HltvMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def match(self, **params: Unpack[HltvMatchTextResponseParams]) -> str: ...
    @overload
    async def match(self, **params: Unpack[HltvMatchDefaultParams]) -> HltvMatchResponse: ...
    @overload
    async def matches(self, **params: Unpack[HltvMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def matches(self, **params: Unpack[HltvMatchesTextResponseParams]) -> str: ...
    @overload
    async def matches(self, **params: Unpack[HltvMatchesDefaultParams]) -> HltvMatchesResponse: ...
    @overload
    async def news(self, **params: Unpack[HltvNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[HltvNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[HltvNewsDefaultParams]) -> HltvNewsResponse: ...
    @overload
    async def news_article(self, **params: Unpack[HltvNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def news_article(self, **params: Unpack[HltvNewsArticleTextResponseParams]) -> str: ...
    @overload
    async def news_article(self, **params: Unpack[HltvNewsArticleDefaultParams]) -> HltvNewsArticleResponse: ...
    @overload
    async def player(self, **params: Unpack[HltvPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[HltvPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[HltvPlayerDefaultParams]) -> HltvPlayerResponse: ...
    @overload
    async def rankings(self, **params: Unpack[HltvRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[HltvRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[HltvRankingsDefaultParams]) -> HltvRankingsResponse: ...
    @overload
    async def results(self, **params: Unpack[HltvResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def results(self, **params: Unpack[HltvResultsTextResponseParams]) -> str: ...
    @overload
    async def results(self, **params: Unpack[HltvResultsDefaultParams]) -> HltvResultsResponse: ...
    @overload
    async def search(self, **params: Unpack[HltvSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[HltvSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[HltvSearchDefaultParams]) -> HltvSearchResponse: ...
    @overload
    async def team(self, **params: Unpack[HltvTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[HltvTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[HltvTeamDefaultParams]) -> HltvTeamResponse: ...
    @overload
    async def transfers(self, **params: Unpack[HltvTransfersStreamParams]) -> BinaryIO: ...
    @overload
    async def transfers(self, **params: Unpack[HltvTransfersTextResponseParams]) -> str: ...
    @overload
    async def transfers(self, **params: Unpack[HltvTransfersDefaultParams]) -> HltvTransfersResponse: ...
    @overload
    async def valve_ranking(self, **params: Unpack[HltvValveRankingStreamParams]) -> BinaryIO: ...
    @overload
    async def valve_ranking(self, **params: Unpack[HltvValveRankingTextResponseParams]) -> str: ...
    @overload
    async def valve_ranking(self, **params: Unpack[HltvValveRankingDefaultParams]) -> HltvValveRankingResponse: ...
    @overload
    async def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsTextResponseParams]) -> str: ...
    @overload
    async def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsDefaultParams]) -> HltvValveRankingDetailsResponse: ...

class _AsyncHltvGroup:
    @overload
    async def coach(self, **params: Unpack[HltvCoachStreamParams]) -> BinaryIO: ...
    @overload
    async def coach(self, **params: Unpack[HltvCoachTextResponseParams]) -> str: ...
    @overload
    async def coach(self, **params: Unpack[HltvCoachDefaultParams]) -> HltvCoachResponse: ...
    @overload
    async def event(self, **params: Unpack[HltvEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[HltvEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[HltvEventDefaultParams]) -> HltvEventResponse: ...
    @overload
    async def events(self, **params: Unpack[HltvEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[HltvEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[HltvEventsDefaultParams]) -> HltvEventsResponse: ...
    @overload
    async def events_archive(self, **params: Unpack[HltvEventsArchiveStreamParams]) -> BinaryIO: ...
    @overload
    async def events_archive(self, **params: Unpack[HltvEventsArchiveTextResponseParams]) -> str: ...
    @overload
    async def events_archive(self, **params: Unpack[HltvEventsArchiveDefaultParams]) -> HltvEventsArchiveResponse: ...
    @overload
    async def match(self, **params: Unpack[HltvMatchStreamParams]) -> BinaryIO: ...
    @overload
    async def match(self, **params: Unpack[HltvMatchTextResponseParams]) -> str: ...
    @overload
    async def match(self, **params: Unpack[HltvMatchDefaultParams]) -> HltvMatchResponse: ...
    @overload
    async def matches(self, **params: Unpack[HltvMatchesStreamParams]) -> BinaryIO: ...
    @overload
    async def matches(self, **params: Unpack[HltvMatchesTextResponseParams]) -> str: ...
    @overload
    async def matches(self, **params: Unpack[HltvMatchesDefaultParams]) -> HltvMatchesResponse: ...
    @overload
    async def news(self, **params: Unpack[HltvNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[HltvNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[HltvNewsDefaultParams]) -> HltvNewsResponse: ...
    @overload
    async def news_article(self, **params: Unpack[HltvNewsArticleStreamParams]) -> BinaryIO: ...
    @overload
    async def news_article(self, **params: Unpack[HltvNewsArticleTextResponseParams]) -> str: ...
    @overload
    async def news_article(self, **params: Unpack[HltvNewsArticleDefaultParams]) -> HltvNewsArticleResponse: ...
    @overload
    async def player(self, **params: Unpack[HltvPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[HltvPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[HltvPlayerDefaultParams]) -> HltvPlayerResponse: ...
    @overload
    async def rankings(self, **params: Unpack[HltvRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rankings(self, **params: Unpack[HltvRankingsTextResponseParams]) -> str: ...
    @overload
    async def rankings(self, **params: Unpack[HltvRankingsDefaultParams]) -> HltvRankingsResponse: ...
    @overload
    async def results(self, **params: Unpack[HltvResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def results(self, **params: Unpack[HltvResultsTextResponseParams]) -> str: ...
    @overload
    async def results(self, **params: Unpack[HltvResultsDefaultParams]) -> HltvResultsResponse: ...
    @overload
    async def search(self, **params: Unpack[HltvSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[HltvSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[HltvSearchDefaultParams]) -> HltvSearchResponse: ...
    @overload
    async def team(self, **params: Unpack[HltvTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[HltvTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[HltvTeamDefaultParams]) -> HltvTeamResponse: ...
    @overload
    async def transfers(self, **params: Unpack[HltvTransfersStreamParams]) -> BinaryIO: ...
    @overload
    async def transfers(self, **params: Unpack[HltvTransfersTextResponseParams]) -> str: ...
    @overload
    async def transfers(self, **params: Unpack[HltvTransfersDefaultParams]) -> HltvTransfersResponse: ...
    @overload
    async def valve_ranking(self, **params: Unpack[HltvValveRankingStreamParams]) -> BinaryIO: ...
    @overload
    async def valve_ranking(self, **params: Unpack[HltvValveRankingTextResponseParams]) -> str: ...
    @overload
    async def valve_ranking(self, **params: Unpack[HltvValveRankingDefaultParams]) -> HltvValveRankingResponse: ...
    @overload
    async def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsTextResponseParams]) -> str: ...
    @overload
    async def valve_ranking_details(self, **params: Unpack[HltvValveRankingDetailsDefaultParams]) -> HltvValveRankingDetailsResponse: ...

HltvCoachDefaultParams = TypedDict('HltvCoachDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvCoachTextResponseParams = TypedDict('HltvCoachTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvCoachStreamParams = TypedDict('HltvCoachStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvEventDefaultParams = TypedDict('HltvEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvEventTextResponseParams = TypedDict('HltvEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvEventStreamParams = TypedDict('HltvEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvEventsDefaultParams = TypedDict('HltvEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HltvEventsTextResponseParams = TypedDict('HltvEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HltvEventsStreamParams = TypedDict('HltvEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HltvEventsArchiveDefaultParams = TypedDict('HltvEventsArchiveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'event_type': NotRequired[list[Literal['MAJOR', 'INTLLAN', 'REGIONALLAN', 'LOCALLAN', 'ONLINE', 'OTHER']]],
    'game_type': NotRequired[Literal['CS16']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'prize_min': NotRequired[int],
    'prize_max': NotRequired[int],
    'team': NotRequired[list[int]],
    'require_all_teams': NotRequired[bool],
    'player': NotRequired[list[int]],
    'require_all_players': NotRequired[bool],
    'offset': NotRequired[int],
}, total=False)

HltvEventsArchiveTextResponseParams = TypedDict('HltvEventsArchiveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'event_type': NotRequired[list[Literal['MAJOR', 'INTLLAN', 'REGIONALLAN', 'LOCALLAN', 'ONLINE', 'OTHER']]],
    'game_type': NotRequired[Literal['CS16']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'prize_min': NotRequired[int],
    'prize_max': NotRequired[int],
    'team': NotRequired[list[int]],
    'require_all_teams': NotRequired[bool],
    'player': NotRequired[list[int]],
    'require_all_players': NotRequired[bool],
    'offset': NotRequired[int],
}, total=False)

HltvEventsArchiveStreamParams = TypedDict('HltvEventsArchiveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'start_date': NotRequired[str],
    'end_date': NotRequired[str],
    'event_type': NotRequired[list[Literal['MAJOR', 'INTLLAN', 'REGIONALLAN', 'LOCALLAN', 'ONLINE', 'OTHER']]],
    'game_type': NotRequired[Literal['CS16']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'prize_min': NotRequired[int],
    'prize_max': NotRequired[int],
    'team': NotRequired[list[int]],
    'require_all_teams': NotRequired[bool],
    'player': NotRequired[list[int]],
    'require_all_players': NotRequired[bool],
    'offset': NotRequired[int],
}, total=False)

HltvMatchDefaultParams = TypedDict('HltvMatchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvMatchTextResponseParams = TypedDict('HltvMatchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvMatchStreamParams = TypedDict('HltvMatchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvMatchesDefaultParams = TypedDict('HltvMatchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HltvMatchesTextResponseParams = TypedDict('HltvMatchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HltvMatchesStreamParams = TypedDict('HltvMatchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HltvNewsDefaultParams = TypedDict('HltvNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

HltvNewsTextResponseParams = TypedDict('HltvNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

HltvNewsStreamParams = TypedDict('HltvNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

HltvNewsArticleDefaultParams = TypedDict('HltvNewsArticleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvNewsArticleTextResponseParams = TypedDict('HltvNewsArticleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvNewsArticleStreamParams = TypedDict('HltvNewsArticleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvPlayerDefaultParams = TypedDict('HltvPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvPlayerTextResponseParams = TypedDict('HltvPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvPlayerStreamParams = TypedDict('HltvPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvRankingsDefaultParams = TypedDict('HltvRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

HltvRankingsTextResponseParams = TypedDict('HltvRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

HltvRankingsStreamParams = TypedDict('HltvRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

HltvResultsDefaultParams = TypedDict('HltvResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'offset': NotRequired[int],
    'event': NotRequired[int],
    'team': NotRequired[int],
    'player': NotRequired[int],
    'opponent': NotRequired[int],
    'best_of': NotRequired[Literal[1, 3, 5]],
    'playoff_match_type': NotRequired[Literal['GRAND_FINAL', 'PLAYOFFS', 'PRE_PLAYOFF']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'map': NotRequired[str],
    'stars': NotRequired[Literal[1, 2, 3, 4, 5]],
}, total=False)

HltvResultsTextResponseParams = TypedDict('HltvResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'offset': NotRequired[int],
    'event': NotRequired[int],
    'team': NotRequired[int],
    'player': NotRequired[int],
    'opponent': NotRequired[int],
    'best_of': NotRequired[Literal[1, 3, 5]],
    'playoff_match_type': NotRequired[Literal['GRAND_FINAL', 'PLAYOFFS', 'PRE_PLAYOFF']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'map': NotRequired[str],
    'stars': NotRequired[Literal[1, 2, 3, 4, 5]],
}, total=False)

HltvResultsStreamParams = TypedDict('HltvResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'offset': NotRequired[int],
    'event': NotRequired[int],
    'team': NotRequired[int],
    'player': NotRequired[int],
    'opponent': NotRequired[int],
    'best_of': NotRequired[Literal[1, 3, 5]],
    'playoff_match_type': NotRequired[Literal['GRAND_FINAL', 'PLAYOFFS', 'PRE_PLAYOFF']],
    'valve_ranked': NotRequired[Literal['RANKED', 'UNRANKED']],
    'map': NotRequired[str],
    'stars': NotRequired[Literal[1, 2, 3, 4, 5]],
}, total=False)

HltvSearchDefaultParams = TypedDict('HltvSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

HltvSearchTextResponseParams = TypedDict('HltvSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

HltvSearchStreamParams = TypedDict('HltvSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

HltvTeamDefaultParams = TypedDict('HltvTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvTeamTextResponseParams = TypedDict('HltvTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvTeamStreamParams = TypedDict('HltvTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'slug': NotRequired[str],
}, total=False)

HltvTransfersDefaultParams = TypedDict('HltvTransfersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
}, total=False)

HltvTransfersTextResponseParams = TypedDict('HltvTransfersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
}, total=False)

HltvTransfersStreamParams = TypedDict('HltvTransfersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
}, total=False)

HltvValveRankingDefaultParams = TypedDict('HltvValveRankingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HltvValveRankingTextResponseParams = TypedDict('HltvValveRankingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HltvValveRankingStreamParams = TypedDict('HltvValveRankingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
    'region': NotRequired[str],
}, total=False)

HltvValveRankingDetailsDefaultParams = TypedDict('HltvValveRankingDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
    'team_id': NotRequired[int],
    'lineup': NotRequired[str],
}, total=False)

HltvValveRankingDetailsTextResponseParams = TypedDict('HltvValveRankingDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
    'team_id': NotRequired[int],
    'lineup': NotRequired[str],
}, total=False)

HltvValveRankingDetailsStreamParams = TypedDict('HltvValveRankingDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
    'team_id': NotRequired[int],
    'lineup': NotRequired[str],
}, total=False)
