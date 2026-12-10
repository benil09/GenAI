import express from 'express'
import ragRoutes from './routes/rag.routes.js'
import { extractVideoId } from './utils/youtube.util.js'
import { GeChunks } from './utils/splitter.util.js'
import { GenerateEmbeddings, SaveToPinecone } from './services/pinecone.service.js'
import { answerQuestion } from './services/rag.service.js'

const app = express()

app.use(express.json())
app.use(express.urlencoded({ extended: true }))
app.use('/api', ragRoutes)

const videoId = extractVideoId("https://youtu.be/qvjRcZcW8CY?si=9HKyqf63azy1J0vh")
// const videoId = "xnUhqXxHCXc"
async function getTrans() {
    try {
        const chunks = await GeChunks(videoId)
        const texts = chunks.map((doc) => doc.pageContent)
        const embedding = await GenerateEmbeddings(texts)
        console.log("total embeddings: ", embedding?.length)
        await SaveToPinecone(videoId, chunks, embedding)
        const answer = await answerQuestion("How linux organizes everything?")
        console.log("Answer:\n", answer)
    } catch (error) {
        console.log("error in getTrans function : ", error)
    }
}
getTrans()

app.listen(3000, () => {
    console.log("Server is running on port 3000")
})
