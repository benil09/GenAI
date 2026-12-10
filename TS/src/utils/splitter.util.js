import { RecursiveCharacterTextSplitter } from "@langchain/textsplitters";
import { getTranscript } from "./youtube.util.js";

//chunking the transcript into the size specified
export async function TextSplitter() {
    try {
        const splitter = new RecursiveCharacterTextSplitter({ chunkSize: 1000, chunkOverlap: 200 });
        return splitter;
    } catch (error) {
        console.log("error", error);
    }
}

// get chunk of the large transcript
export async function GeChunks(videoId) {
    const transcript = await getTranscript(videoId)
    if (!transcript) {
        throw new Error("No transcript is available in this video");
    }
    const splitter = await TextSplitter()
    const chunks = await splitter.createDocuments([transcript])
    return chunks;
}
