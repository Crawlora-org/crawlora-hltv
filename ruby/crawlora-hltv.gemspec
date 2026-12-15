require_relative "lib/crawlora/hltv/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-hltv"
  spec.version = Crawlora::Hltv::VERSION
  spec.summary = "HLTV API client for Crawlora (16 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted HLTV API. Access Counter-Strike fixtures, results, events, rankings, teams, players, coaches, transfers, and news. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=hltv-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-hltv", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-hltv/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
