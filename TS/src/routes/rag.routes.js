import { Router } from "express";
import { ingestVideo, askQuestion, fetchEmbedding } from "../controllers/rag.controller.js";

const router = Router();

router.post("/ingest", ingestVideo);
router.post("/ask", askQuestion);
router.get("/embeddings/:id", fetchEmbedding);

export default router;
