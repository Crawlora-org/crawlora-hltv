import { HLTVClient } from "../src/index.js";

const client = new HLTVClient({ apiKey: "test-key" });
void client.coach({"id": 1});
void client.request("hltv-coach", {"id": 1});
const streamResponse: Promise<Response> = client.request("hltv-coach", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("hltv-coach", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.coach({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("hltv-coach", {"id": 1, "slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("hltv-coach", {"id": 1}, { responseType: "text" });
void rawText;


void client.events();
void client.request("hltv-events");
// @ts-expect-error The selected operation requires its documented params.
void client.coach();
