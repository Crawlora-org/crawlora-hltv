use crawlora_hltv::{Client, HltvMatchesParams, ModelHltvMatchesResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.hltv.matches(Default::default()).await?;
    let data: ModelHltvMatchesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
