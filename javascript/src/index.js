import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class HLTVClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-hltv-js/0.1.0" });
    this["coach"] = (...args) => this.request("hltv-coach", ...args);
    this["event"] = (...args) => this.request("hltv-event", ...args);
    this["events"] = (...args) => this.request("hltv-events", ...args);
    this["eventsArchive"] = (...args) => this.request("hltv-events-archive", ...args);
    this["match"] = (...args) => this.request("hltv-match", ...args);
    this["matches"] = (...args) => this.request("hltv-matches", ...args);
    this["news"] = (...args) => this.request("hltv-news", ...args);
    this["newsArticle"] = (...args) => this.request("hltv-news-article", ...args);
    this["player"] = (...args) => this.request("hltv-player", ...args);
    this["rankings"] = (...args) => this.request("hltv-rankings", ...args);
    this["results"] = (...args) => this.request("hltv-results", ...args);
    this["search"] = (...args) => this.request("hltv-search", ...args);
    this["team"] = (...args) => this.request("hltv-team", ...args);
    this["transfers"] = (...args) => this.request("hltv-transfers", ...args);
    this["valveRanking"] = (...args) => this.request("hltv-valve-ranking", ...args);
    this["valveRankingDetails"] = (...args) => this.request("hltv-valve-ranking-details", ...args);
  }
}

export { HLTVClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default HLTVClient;
