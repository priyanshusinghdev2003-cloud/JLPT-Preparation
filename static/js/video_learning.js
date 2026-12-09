const VideoLearning = (() => {
    const FAVORITES_KEY = "jlpt_video_favorites";
    let captions = [];
    let player = null;
    let captionTimer = null;
    let popup = null;
    let popupPoll = null;
    let messageHandler = null;
    let lookupRequest = 0;
    let activeCaptionIndex = -1;

    function setStatus(message, isError = false) {
        const status = document.getElementById("video-import-status");
        status.textContent = message;
        status.classList.toggle("is-error", isError);
    }

    function readFavorites() {
        const raw = localStorage.getItem(FAVORITES_KEY);
        if (!raw) return [];
        const parsed = JSON.parse(raw);
        if (!Array.isArray(parsed)) {
            throw new Error("Saved favorite vocabulary has an invalid format.");
        }
        return parsed.filter(item =>
            item &&
            typeof item.word === "string" &&
            typeof item.reading === "string" &&
            typeof item.meaning === "string"
        ).map(item => {
            if (item.jlpt_levels !== undefined && !Array.isArray(item.jlpt_levels)) {
                throw new Error("Saved favorite vocabulary has invalid JLPT levels.");
            }
            return { ...item, jlpt_levels: item.jlpt_levels || [] };
        });
    }

    function renderFavorites() {
        const container = document.getElementById("video-favorites-list");
        const count = document.getElementById("video-favorites-count");
        container.replaceChildren();

        try {
            const favorites = readFavorites();
            count.textContent = `${favorites.length} ${favorites.length === 1 ? "word" : "words"}`;
            if (!favorites.length) {
                const empty = document.createElement("p");
                empty.className = "video-favorites-empty";
                empty.textContent = "No favorite words saved yet.";
                container.appendChild(empty);
                return;
            }

            favorites.forEach((item, index) => {
                const card = document.createElement("article");
                card.className = "video-favorite-card";

                const heading = document.createElement("h4");
                heading.textContent = `${item.word} 【${item.reading}】`;

                const meaning = document.createElement("p");
                meaning.textContent = item.meaning;

                const level = document.createElement("p");
                level.textContent = item.jlpt_levels.length
                    ? item.jlpt_levels.join(", ")
                    : "No JLPT level listed";

                const remove = document.createElement("button");
                remove.type = "button";
                remove.className = "btn btn-outline-sm";
                remove.textContent = "Remove favorite";
                remove.addEventListener("click", () => removeFavorite(index));

                card.append(heading, meaning, level, remove);
                container.appendChild(card);
            });
        } catch (error) {
            count.textContent = "";
            container.textContent = error.message || "Could not load saved favorites.";
        }
    }

    function saveFavorite(entry) {
        try {
            const favorites = readFavorites();
            const exists = favorites.some(item =>
                item.word === entry.word && item.reading === entry.reading
            );
            if (exists) {
                setStatus(`${entry.word} is already in your favorite vocabulary list.`);
                return;
            }
            favorites.unshift({
                word: entry.word,
                reading: entry.reading,
                meaning: entry.meanings.join("; "),
                jlpt_levels: entry.jlpt_levels,
                jisho_url: entry.jisho_url
            });
            localStorage.setItem(FAVORITES_KEY, JSON.stringify(favorites));
            renderFavorites();
            setStatus(`${entry.word} added to your browser's favorite vocabulary list.`);
        } catch (error) {
            setStatus(error.message || "Could not save this favorite word.", true);
        }
    }

    function removeFavorite(index) {
        try {
            const favorites = readFavorites();
            favorites.splice(index, 1);
            localStorage.setItem(FAVORITES_KEY, JSON.stringify(favorites));
            renderFavorites();
        } catch (error) {
            setStatus(error.message || "Could not remove this favorite word.", true);
        }
    }

    function renderEntry(entry) {
        const card = document.createElement("article");
        card.className = "video-dictionary-entry";

        const heading = document.createElement("h4");
        const ruby = document.createElement("ruby");
        ruby.appendChild(document.createTextNode(entry.word));
        if (entry.reading && entry.reading !== entry.word) {
            const reading = document.createElement("rt");
            reading.textContent = entry.reading;
            ruby.appendChild(reading);
        }
        heading.appendChild(ruby);
        card.appendChild(heading);

        const level = document.createElement("span");
        level.className = "video-dictionary-level";
        level.textContent = entry.jlpt_levels.length
            ? entry.jlpt_levels.join(", ")
            : "No JLPT level listed";
        card.appendChild(level);

        const meanings = document.createElement("ul");
        entry.meanings.forEach(meaning => {
            const item = document.createElement("li");
            item.textContent = meaning;
            meanings.appendChild(item);
        });
        card.appendChild(meanings);

        const actions = document.createElement("div");
        actions.className = "video-dictionary-actions";

        const favorite = document.createElement("button");
        favorite.type = "button";
        favorite.className = "btn btn-primary";
        favorite.textContent = "Add to favorites";
        favorite.addEventListener("click", () => saveFavorite(entry));

        const jishoLink = document.createElement("a");
        jishoLink.className = "btn btn-outline";
        jishoLink.href = entry.jisho_url;
        jishoLink.target = "_blank";
        jishoLink.rel = "noopener noreferrer";
        jishoLink.textContent = "Open Jisho";

        actions.append(favorite, jishoLink);
        card.appendChild(actions);
        return card;
    }

    async function lookupWord(word) {
        const message = document.getElementById("video-word-message");
        const results = document.getElementById("video-word-results");
        const requestId = ++lookupRequest;
        message.textContent = `Looking up ${word} in Jisho…`;
        results.replaceChildren();

        try {
            const response = await fetch(`/api/video/jisho?word=${encodeURIComponent(word)}`);
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || "Jisho lookup failed.");
            if (requestId !== lookupRequest) return;
            if (!result.entries.length) {
                message.textContent = `No Jisho entry found for ${word}.`;
                return;
            }
            message.textContent = `Jisho results for ${word}`;
            result.entries.forEach(entry => results.appendChild(renderEntry(entry)));
        } catch (error) {
            if (requestId === lookupRequest) {
                message.textContent = error.message || "Jisho lookup failed.";
            }
        }
    }

    function renderCaption(caption) {
        const container = document.getElementById("video-caption-text");
        container.replaceChildren();
        caption.tokens.forEach(token => {
            if (!/[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff]/.test(token.text)) {
                container.appendChild(document.createTextNode(token.text));
                return;
            }

            const button = document.createElement("button");
            button.type = "button";
            button.className = "video-word-token";
            button.setAttribute("aria-label", `Look up ${token.text}`);

            const ruby = document.createElement("ruby");
            ruby.appendChild(document.createTextNode(token.text));
            if (token.reading && token.reading !== token.text) {
                const reading = document.createElement("rt");
                reading.textContent = token.reading;
                ruby.appendChild(reading);
            }
            button.appendChild(ruby);
            button.addEventListener("click", () => lookupWord(token.text));
            container.appendChild(button);
        });
    }

    function findCaptionIndex(currentTime) {
        let low = 0;
        let high = captions.length - 1;
        while (low <= high) {
            const middle = Math.floor((low + high) / 2);
            const caption = captions[middle];
            if (currentTime < caption.start) {
                high = middle - 1;
            } else if (currentTime >= caption.end) {
                low = middle + 1;
            } else {
                return middle;
            }
        }
        return -1;
    }

    function syncCaption() {
        if (!player || typeof player.getCurrentTime !== "function") return;
        const index = findCaptionIndex(player.getCurrentTime());
        if (index === activeCaptionIndex) return;
        activeCaptionIndex = index;
        const container = document.getElementById("video-caption-text");
        if (index < 0) {
            container.textContent = "Play the video to follow its Japanese captions.";
            return;
        }
        renderCaption(captions[index]);
    }

    function resetPlayerElement() {
        const frame = document.querySelector(".youtube-player-frame");
        frame.replaceChildren();
        const target = document.createElement("div");
        target.id = "youtube-player";
        frame.appendChild(target);
    }

    function loadYouTubeApi() {
        if (window.YT && window.YT.Player) return Promise.resolve();
        return new Promise((resolve, reject) => {
            const previousCallback = window.onYouTubeIframeAPIReady;
            const script = document.querySelector('script[src="https://www.youtube.com/iframe_api"]');
            window.onYouTubeIframeAPIReady = () => {
                if (typeof previousCallback === "function") previousCallback();
                resolve();
            };
            if (!script) {
                const apiScript = document.createElement("script");
                apiScript.src = "https://www.youtube.com/iframe_api";
                apiScript.onerror = () => reject(new Error("Could not load the YouTube player."));
                document.head.appendChild(apiScript);
            }
            window.setTimeout(() => {
                if (!window.YT || !window.YT.Player) {
                    reject(new Error("YouTube player did not become ready."));
                }
            }, 15000);
        });
    }

    async function createPlayer(videoId) {
        clearInterval(captionTimer);
        if (player && typeof player.destroy === "function") player.destroy();
        player = null;
        activeCaptionIndex = -1;
        resetPlayerElement();

        try {
            await loadYouTubeApi();
            player = new window.YT.Player("youtube-player", {
                videoId,
                playerVars: {
                    enablejsapi: 1,
                    origin: window.location.origin,
                    rel: 0
                },
                events: {
                    onReady: () => {
                        captionTimer = window.setInterval(syncCaption, 250);
                        syncCaption();
                    },
                    onError: () => setStatus(
                        "Captions were imported, but YouTube could not play this embedded video.",
                        true
                    )
                }
            });
        } catch (error) {
            setStatus(error.message || "Could not load the YouTube player.", true);
        }
    }

    function finishPopupWait() {
        window.removeEventListener("message", messageHandler);
        window.clearInterval(popupPoll);
        popupPoll = null;
        messageHandler = null;
        popup = null;
        document.getElementById("btn-import-youtube").disabled = false;
    }

    function handleImportResult(result) {
        if (result.error) {
            setStatus(result.error, true);
            return;
        }
        if (!Array.isArray(result.captions) || !result.captions.length) {
            setStatus("Japanese transcript not found for this video.", true);
            return;
        }

        captions = result.captions;
        document.getElementById("video-study-workspace").classList.remove("hidden");
        document.getElementById("video-word-message").textContent =
            "Click a word in the current caption to see its reading, meaning, and JLPT level.";
        document.getElementById("video-word-results").replaceChildren();
        const initialCaption = captions.find(caption => caption.tokens && caption.tokens.length);
        if (initialCaption) renderCaption(initialCaption);
        renderFavorites();
        createPlayer(result.video_id);
        setStatus("Japanese transcript imported. Play the video to follow along.");
    }

    function importVideo() {
        const input = document.getElementById("youtube-video-url");
        const button = document.getElementById("btn-import-youtube");
        const videoUrl = input.value.trim();
        if (!videoUrl) {
            setStatus("Paste a YouTube video link first.", true);
            input.focus();
            return;
        }

        setStatus("Opening Google authorization…");
        button.disabled = true;
        messageHandler = event => {
            if (
                event.origin !== window.location.origin ||
                event.source !== popup ||
                !event.data ||
                event.data.type !== "jlpt-youtube-import-result"
            ) {
                return;
            }
            finishPopupWait();
            handleImportResult(event.data.result || {});
        };
        window.addEventListener("message", messageHandler);

        popup = window.open(
            `/api/youtube/oauth/start?url=${encodeURIComponent(videoUrl)}`,
            "_blank",
            "popup,width=520,height=680"
        );
        if (!popup) {
            finishPopupWait();
            setStatus("Allow pop-ups to authorize YouTube caption access.", true);
            return;
        }
        popupPoll = window.setInterval(() => {
            if (popup && popup.closed) {
                finishPopupWait();
                setStatus("YouTube authorization was closed before import finished.", true);
            }
        }, 500);
    }

    function init() {
        document.getElementById("btn-import-youtube").addEventListener("click", importVideo);
        document.getElementById("youtube-video-url").addEventListener("keydown", event => {
            if (event.key === "Enter") importVideo();
        });
        renderFavorites();
    }

    window.addEventListener("DOMContentLoaded", init);
    return { renderFavorites };
})();

window.VideoLearning = VideoLearning;
