import { extractVideoId } from "../utils/youtube.util.js";
import { GeChunks } from "../utils/splitter.util.js";
import { GenerateEmbeddings, SaveToPinecone, getEmbeddingById } from "../services/pinecone.service.js";
import { answerQuestion } from "../services/rag.service.js";

export async function ingestVideo(req, res) {
    try {
        const { url, videoId: rawVideoId } = req.body;
        const videoId = rawVideoId || extractVideoId(url);

        if (!videoId) {
            return res.status(400).json({ error: "Valid YouTube URL or videoId is required" });
        }

        const chunks = await GeChunks(videoId);
        const texts = chunks.map((doc) => doc.pageContent);
        const embedding = await GenerateEmbeddings(texts);
        const savedCount = await SaveToPinecone(videoId, chunks, embedding);

        return res.status(200).json({ videoId, savedCount });
    } catch (error) {
        return res.status(500).json({ error: error.message });
    }
}

export async function askQuestion(req, res) {
    try {
        const { question } = req.body;

        if (!question) {
            return res.status(400).json({ error: "question is required" });
        }

        const answer = await answerQuestion(question);
        return res.status(200).json({ answer });
    } catch (error) {
        return res.status(500).json({ error: error.message });
    }
}

export async function fetchEmbedding(req, res) {
    try {
        const { id } = req.params;
        const records = await getEmbeddingById(id);
        return res.status(200).json(records);
    } catch (error) {
        return res.status(500).json({ error: error.message });
    }
}
