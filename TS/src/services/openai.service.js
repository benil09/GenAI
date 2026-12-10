import { ChatOpenAI, OpenAIEmbeddings } from "@langchain/openai"
import dotenv from 'dotenv'
import { PineconeStore } from "@langchain/pinecone"
import { index } from "../config/pineconedb.js"
dotenv.config()
const key = process.env.OPENAI_API_KEY
const model = new ChatOpenAI({
    model: "gpt-4o-mini",
    temperature: 0.5,
    openAiApiKey: key,
})

const embedding = new OpenAIEmbeddings({
    model: "text-embedding-3-small",
    dimensions: 1536,
    openAiApiKey: key,
})

export const vectorStore = await PineconeStore.fromExistingIndex(embedding, {
    pineconeIndex: index
})


export const retriever = vectorStore.asRetriever(
    {
        searchType: "similarity",
        k: 5,
    }
)


export const invokeEmbedding = async (texts) => {
    const res = await embedding.embedDocuments(texts)
    return res;
}

export const invokeModel = async (prompt) => {
    const res = await model.invoke(prompt)
    return res;
}

