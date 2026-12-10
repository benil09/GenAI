import { YoutubeTranscript } from "youtube-transcript";

export const getTranscript = async (id) => {
    try {
        const transcript = await YoutubeTranscript.fetchTranscript(id, {
            lang: "en",
            country: "US"
        })
        return transcript.map((item) => item.text).join(" ");
    } catch (error) {
        console.log("No transcript is available in this video", error);
    }
}

// extract id from the video link
export function extractVideoId(url) {
    try {
        const parsedUrl = new URL(url);

        if (parsedUrl.hostname === "youtu.be") {
            return parsedUrl.pathname.slice(1);
        }

        if (
            parsedUrl.hostname === "www.youtube.com" ||
            parsedUrl.hostname === "youtube.com" ||
            parsedUrl.hostname === "m.youtube.com"
        ) {
            if (parsedUrl.pathname === "/watch") {
                return parsedUrl.searchParams.get("v");
            }

            if (
                parsedUrl.pathname.startsWith("/embed/") ||
                parsedUrl.pathname.startsWith("/shorts/")
            ) {
                return parsedUrl.pathname.split("/")[2];
            }
        }

        return null;
    } catch {
        return null;
    }
}
