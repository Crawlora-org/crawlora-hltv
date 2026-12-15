require "json"
require "net/http"
require "uri"

module Crawlora
  module Hltv
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"hltv-coach": {"bodyParam": null, "bodyRequired": false, "id": "hltv-coach", "method": "GET", "params": [{"description": "HLTV numeric coach id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2154}, {"description": "Cosmetic coach slug; HLTV resolves the coach by id", "in": "query", "name": "slug", "type": "string", "x-example": "hally"}], "path": "/hltv/coach", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-event": {"bodyParam": null, "bodyRequired": false, "id": "hltv-event", "method": "GET", "params": [{"description": "HLTV numeric event id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 8050}, {"description": "Cosmetic event slug; HLTV resolves the event by id", "in": "query", "name": "slug", "type": "string", "x-example": "pgl-masters-bucharest-2026"}], "path": "/hltv/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-events": {"bodyParam": null, "bodyRequired": false, "id": "hltv-events", "method": "GET", "params": [], "path": "/hltv/events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltv-events-archive": {"bodyParam": null, "bodyRequired": false, "id": "hltv-events-archive", "method": "GET", "params": [{"description": "First day of the window (YYYY-MM-DD); send with end_date", "in": "query", "name": "start_date", "type": "string", "x-example": "2024-01-01"}, {"description": "Last day of the window (YYYY-MM-DD); send with start_date", "in": "query", "name": "end_date", "type": "string", "x-example": "2024-12-31"}, {"collectionFormat": "multi", "description": "Event type; repeat for several (matches any)", "in": "query", "items": {"enum": ["MAJOR", "INTLLAN", "REGIONALLAN", "LOCALLAN", "ONLINE", "OTHER"], "type": "string"}, "name": "event_type", "type": "array"}, {"description": "Game: only CS16 (Counter-Strike 1.6 archive, ignores the date window) changes the list", "enum": ["CS16"], "in": "query", "name": "game_type", "type": "string"}, {"description": "Only events with or without Valve ranking", "enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"description": "Minimum prize pool in USD; send with prize_max", "in": "query", "name": "prize_min", "type": "integer", "x-example": 500000}, {"description": "Maximum prize pool in USD; send with prize_min", "in": "query", "name": "prize_max", "type": "integer", "x-example": 2000000}, {"collectionFormat": "multi", "description": "HLTV team id the event must have attending; repeat for several (matches any)", "in": "query", "items": {"type": "integer"}, "name": "team", "type": "array", "x-example": 4608}, {"description": "With two or more team ids, require every team to attend", "in": "query", "name": "require_all_teams", "type": "boolean"}, {"collectionFormat": "multi", "description": "HLTV player id the event must have attending; repeat for several (matches any)", "in": "query", "items": {"type": "integer"}, "name": "player", "type": "array", "x-example": 11893}, {"description": "With two or more player ids, require every player to attend", "in": "query", "name": "require_all_players", "type": "boolean"}, {"description": "Event offset; 0 is the newest page, 50 the next", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/hltv/events-archive", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_date", "type": "string"}, {"in": "query", "name": "end_date", "type": "string"}, {"collectionFormat": "multi", "enum": ["MAJOR", "INTLLAN", "REGIONALLAN", "LOCALLAN", "ONLINE", "OTHER"], "in": "query", "name": "event_type", "type": "array"}, {"enum": ["CS16"], "in": "query", "name": "game_type", "type": "string"}, {"enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"in": "query", "name": "prize_min", "type": "integer"}, {"in": "query", "name": "prize_max", "type": "integer"}, {"collectionFormat": "multi", "in": "query", "name": "team", "type": "array"}, {"in": "query", "name": "require_all_teams", "type": "boolean"}, {"collectionFormat": "multi", "in": "query", "name": "player", "type": "array"}, {"in": "query", "name": "require_all_players", "type": "boolean"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltv-match": {"bodyParam": null, "bodyRequired": false, "id": "hltv-match", "method": "GET", "params": [{"description": "HLTV numeric match id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2399417}, {"description": "Cosmetic match slug; HLTV resolves the match by id", "in": "query", "name": "slug", "type": "string", "x-example": "furia-vs-betboom-thunderpick-world-championship-2026"}], "path": "/hltv/match", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-matches": {"bodyParam": null, "bodyRequired": false, "id": "hltv-matches", "method": "GET", "params": [], "path": "/hltv/matches", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltv-news": {"bodyParam": null, "bodyRequired": false, "id": "hltv-news", "method": "GET", "params": [], "path": "/hltv/news", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "hltv-news-article": {"bodyParam": null, "bodyRequired": false, "id": "hltv-news-article", "method": "GET", "params": [{"description": "HLTV numeric news article id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 45900}, {"description": "Cosmetic article slug; HLTV resolves the article by id", "in": "query", "name": "slug", "type": "string", "x-example": "furia-outlast-navi-for-beijing-playoffs"}], "path": "/hltv/news-article", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-player": {"bodyParam": null, "bodyRequired": false, "id": "hltv-player", "method": "GET", "params": [{"description": "HLTV numeric player id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 2023}, {"description": "Cosmetic player slug; HLTV resolves the player by id", "in": "query", "name": "slug", "type": "string", "x-example": "fallen"}], "path": "/hltv/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-rankings": {"bodyParam": null, "bodyRequired": false, "id": "hltv-rankings", "method": "GET", "params": [{"description": "Ranking snapshot date (YYYY-MM-DD); omit for the current ranking", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-12"}, {"description": "Country or region from the ranking page's own region selector", "in": "query", "name": "country", "type": "string", "x-example": "Denmark"}], "path": "/hltv/rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-results": {"bodyParam": null, "bodyRequired": false, "id": "hltv-results", "method": "GET", "params": [{"description": "Result offset; 0 is the newest page, 100 is the next page", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "HLTV event id to limit results to one tournament", "in": "query", "name": "event", "type": "integer", "x-example": 8050}, {"description": "HLTV team id to limit results to one team", "in": "query", "name": "team", "type": "integer", "x-example": 8297}, {"description": "HLTV player id to limit results to matches that player played", "in": "query", "name": "player", "type": "integer", "x-example": 11893}, {"description": "HLTV team id; with team, only matches between the two teams (head to head)", "in": "query", "name": "opponent", "type": "integer", "x-example": 6665}, {"description": "Series length: only best-of-1, best-of-3 or best-of-5 matches", "enum": [1, 3, 5], "in": "query", "name": "best_of", "type": "integer"}, {"description": "Playoff stage filter", "enum": ["GRAND_FINAL", "PLAYOFFS", "PRE_PLAYOFF"], "in": "query", "name": "playoff_match_type", "type": "string"}, {"description": "Only matches of Valve-ranked or unranked events", "enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"description": "Map slug to limit results to matches where it was played; see the response `maps` list", "in": "query", "name": "map", "type": "string", "x-example": "de_mirage"}, {"description": "Minimum star rating; one of 1, 2, 3, 4, 5", "enum": [1, 2, 3, 4, 5], "in": "query", "name": "stars", "type": "integer", "x-example": 3}], "path": "/hltv/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "event", "type": "integer"}, {"in": "query", "name": "team", "type": "integer"}, {"in": "query", "name": "player", "type": "integer"}, {"in": "query", "name": "opponent", "type": "integer"}, {"enum": ["1", "3", "5"], "in": "query", "name": "best_of", "type": "integer"}, {"enum": ["GRAND_FINAL", "PLAYOFFS", "PRE_PLAYOFF"], "in": "query", "name": "playoff_match_type", "type": "string"}, {"enum": ["RANKED", "UNRANKED"], "in": "query", "name": "valve_ranked", "type": "string"}, {"in": "query", "name": "map", "type": "string"}, {"enum": ["1", "2", "3", "4", "5"], "in": "query", "name": "stars", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltv-search": {"bodyParam": null, "bodyRequired": false, "id": "hltv-search", "method": "GET", "params": [{"description": "Search term, 1-100 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "furia"}], "path": "/hltv/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-team": {"bodyParam": null, "bodyRequired": false, "id": "hltv-team", "method": "GET", "params": [{"description": "HLTV numeric team id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 8297}, {"description": "Cosmetic team slug; HLTV resolves the team by id", "in": "query", "name": "slug", "type": "string", "x-example": "furia"}], "path": "/hltv/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-transfers": {"bodyParam": null, "bodyRequired": false, "id": "hltv-transfers", "method": "GET", "params": [{"description": "Feed page; 0 is the newest page", "in": "query", "name": "page", "type": "integer", "x-example": 0}], "path": "/hltv/transfers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "hltv-valve-ranking": {"bodyParam": null, "bodyRequired": false, "id": "hltv-valve-ranking", "method": "GET", "params": [{"description": "Ranking snapshot date (YYYY-MM-DD); omit for the current snapshot", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-31"}, {"description": "Region from the page's own selector: Europe, Americas or Asia", "in": "query", "name": "region", "type": "string", "x-example": "Europe"}], "path": "/hltv/valve-ranking", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "region", "type": "string"}], "security": ["ApiKeyAuth"]}, "hltv-valve-ranking-details": {"bodyParam": null, "bodyRequired": false, "id": "hltv-valve-ranking-details", "method": "GET", "params": [{"description": "Ranking snapshot date (YYYY-MM-DD); omit for the current snapshot", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-10"}, {"description": "HLTV team id; its five-player lineup is resolved from the ranking snapshot", "in": "query", "name": "team_id", "type": "integer", "x-example": 4494}, {"description": "Five comma-separated HLTV player ids (mutually exclusive with team_id)", "in": "query", "name": "lineup", "type": "string", "x-example": "18072,18221,20312,22279,24457"}], "path": "/hltv/valve-ranking-details", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "team_id", "type": "integer"}, {"in": "query", "name": "lineup", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["hltv-coach", "hltv-event", "hltv-events", "hltv-events-archive", "hltv-match", "hltv-matches", "hltv-news", "hltv-news-article", "hltv-player", "hltv-rankings", "hltv-results", "hltv-search", "hltv-team", "hltv-transfers", "hltv-valve-ranking", "hltv-valve-ranking-details"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-hltv-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('coach') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-coach', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-event', params, response_type: response_type)
      end
      define_method('events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-events', params, response_type: response_type)
      end
      define_method('events_archive') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-events-archive', params, response_type: response_type)
      end
      define_method('match') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-match', params, response_type: response_type)
      end
      define_method('matches') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-matches', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-news', params, response_type: response_type)
      end
      define_method('news_article') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-news-article', params, response_type: response_type)
      end
      define_method('player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-player', params, response_type: response_type)
      end
      define_method('rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-rankings', params, response_type: response_type)
      end
      define_method('results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-results', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-search', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-team', params, response_type: response_type)
      end
      define_method('transfers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-transfers', params, response_type: response_type)
      end
      define_method('valve_ranking') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-valve-ranking', params, response_type: response_type)
      end
      define_method('valve_ranking_details') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('hltv-valve-ranking-details', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
