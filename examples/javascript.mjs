import { HLTVClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new HLTVClient({ apiKey });

  const news = await client.news({  });
  console.log("news", news);
  const search = await client.search({ query: "Natus Vincere" });
  console.log("search", search);
