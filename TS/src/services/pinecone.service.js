import { invokeEmbedding } from "./openai.service.js";
import { index } from "../config/pineconedb.js";

export async function GenerateEmbeddings(texts) {
    try {
        const embeddings = await invokeEmbedding(texts);
        return embeddings;
    } catch (error) {
        console.log("error", error);
    }
}

// save to pinecone
export async function SaveToPinecone(videoId, chunks, embeddings) {
    try {
        const records = chunks.map((chunk, i) => ({
            id: `${videoId}-chunk-${i}`,
            values: embeddings[i],
            metadata: {
                videoId,
                chunkIndex: i,
                text: chunk.pageContent,
            },
        }));

        await index.upsert({ records });
        console.log(`Saved ${records.length} vectors to Pinecone`);
        return records.length;
    } catch (error) {
        console.log("error saving to pinecone", error);
        throw error;
    }
}

export const getEmbeddingById = async (embId) => {
    try {
        const records = await index.fetch({ ids: [embId] });
        return records;
    } catch (error) {
        console.log("error fetching from pinecone", error);
        throw error;
    }
}
