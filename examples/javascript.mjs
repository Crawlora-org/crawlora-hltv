import { HLTVClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new HLTVClient({ apiKey });

  const matches = await client.matches({  });
  console.log("matches", matches);
  const search = await client.search({ query: "Natus Vincere" });
  console.log("search", search);
