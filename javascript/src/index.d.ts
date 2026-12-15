import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class HLTVClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coach(params: OperationParamsMap["hltv-coach"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["hltv-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  events(params?: OperationParamsMap["hltv-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventsArchive(params?: OperationParamsMap["hltv-events-archive"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  match(params: OperationParamsMap["hltv-match"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  matches(params?: OperationParamsMap["hltv-matches"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["hltv-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsArticle(params: OperationParamsMap["hltv-news-article"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["hltv-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rankings(params?: OperationParamsMap["hltv-rankings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  results(params?: OperationParamsMap["hltv-results"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["hltv-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["hltv-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transfers(params?: OperationParamsMap["hltv-transfers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  valveRanking(params?: OperationParamsMap["hltv-valve-ranking"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  valveRankingDetails(params?: OperationParamsMap["hltv-valve-ranking-details"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coach(params: OperationParamsMap["hltv-coach"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["hltv-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  events(params?: OperationParamsMap["hltv-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventsArchive(params?: OperationParamsMap["hltv-events-archive"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  match(params: OperationParamsMap["hltv-match"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  matches(params?: OperationParamsMap["hltv-matches"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["hltv-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsArticle(params: OperationParamsMap["hltv-news-article"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["hltv-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rankings(params?: OperationParamsMap["hltv-rankings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  results(params?: OperationParamsMap["hltv-results"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["hltv-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["hltv-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transfers(params?: OperationParamsMap["hltv-transfers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  valveRanking(params?: OperationParamsMap["hltv-valve-ranking"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  valveRankingDetails(params?: OperationParamsMap["hltv-valve-ranking-details"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  coach(...args: OperationRequestArgs<"hltv-coach">): Promise<OperationResponseMap["hltv-coach"]>;
  event(...args: OperationRequestArgs<"hltv-event">): Promise<OperationResponseMap["hltv-event"]>;
  events(...args: OperationRequestArgs<"hltv-events">): Promise<OperationResponseMap["hltv-events"]>;
  eventsArchive(...args: OperationRequestArgs<"hltv-events-archive">): Promise<OperationResponseMap["hltv-events-archive"]>;
  match(...args: OperationRequestArgs<"hltv-match">): Promise<OperationResponseMap["hltv-match"]>;
  matches(...args: OperationRequestArgs<"hltv-matches">): Promise<OperationResponseMap["hltv-matches"]>;
  news(...args: OperationRequestArgs<"hltv-news">): Promise<OperationResponseMap["hltv-news"]>;
  newsArticle(...args: OperationRequestArgs<"hltv-news-article">): Promise<OperationResponseMap["hltv-news-article"]>;
  player(...args: OperationRequestArgs<"hltv-player">): Promise<OperationResponseMap["hltv-player"]>;
  rankings(...args: OperationRequestArgs<"hltv-rankings">): Promise<OperationResponseMap["hltv-rankings"]>;
  results(...args: OperationRequestArgs<"hltv-results">): Promise<OperationResponseMap["hltv-results"]>;
  search(...args: OperationRequestArgs<"hltv-search">): Promise<OperationResponseMap["hltv-search"]>;
  team(...args: OperationRequestArgs<"hltv-team">): Promise<OperationResponseMap["hltv-team"]>;
  transfers(...args: OperationRequestArgs<"hltv-transfers">): Promise<OperationResponseMap["hltv-transfers"]>;
  valveRanking(...args: OperationRequestArgs<"hltv-valve-ranking">): Promise<OperationResponseMap["hltv-valve-ranking"]>;
  valveRankingDetails(...args: OperationRequestArgs<"hltv-valve-ranking-details">): Promise<OperationResponseMap["hltv-valve-ranking-details"]>;
}
export { HLTVClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default HLTVClient;
