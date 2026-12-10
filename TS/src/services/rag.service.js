import { PromptTemplate } from "@langchain/core/prompts";
import { invokeModel, retriever } from "./openai.service.js";

// Retriever step -> takes the question and returns the relevant chunks from the pinecone based on the similarity of the question
export async function getReleventChunk(question) {
    try {
        return await retriever.invoke(question)
    } catch (error) {
        console.log("error", error);
        throw error;
    }
}

// Augmentation step -> combine retrieved chunks with the user's question into a prompt
const ragPrompt = new PromptTemplate({
    template: `
You are a helpful assistant.
Answer ONLY from the provided video transcript context.
If the context is insufficient, just say you don't know.

Context: {context}
Question: {question}`,
    inputVariables: ["context", "question"]
});

// taking the output from the retriver and combining it with the question 
export async function augmentPrompt(question, docs) {
    const context = docs.map((doc) => doc.pageContent).join("\n\n");
    return await ragPrompt.invoke({ context, question });
}

// Generation step -> retrieve, augment, and invoke the LLM
export async function answerQuestion(question) {
    try {
        const docs = await getReleventChunk(question);
        const finalPrompt = await augmentPrompt(question, docs);
        const response = await invokeModel(finalPrompt);
        return response.content;
    } catch (error) {
        console.log("error generating answer", error);
        throw error;
    }
}
