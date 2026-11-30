/**
 * 日本語道場 (Nihongo Dojo) - Speaking Practice & Pronunciation Checker
 * Web Speech Recognition (ja-JP), Native TTS Reading, and Intelligent Text Diff Accuracy
 */

const Speaking = (() => {
    let passages = [];
    let currentPassageIndex = 0;
    let isFuriganaVisible = true;
    let isTranslationVisible = false;

    // Speech Recognition
    let recognition = null;
    let isRecording = false;
    let recognizedTranscript = "";

    function initSpeechRecognition() {
        const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (!SpeechRec) {
            console.warn("Speech Recognition API not supported in this browser.");
            const bannerText = document.getElementById("mic-status-text");
            if (bannerText) {
                bannerText.innerHTML = '<span style="color: #ea580c;">⚠️ Note: Microphone speech recognition is best supported in Chrome, Edge, or Safari. You can also paste/type your speech in the box to test!</span>';
            }
            return;
        }

        recognition = new SpeechRec();
        recognition.lang = "ja-JP"; // Japanese recognition
        recognition.continuous = true;
        recognition.interimResults = true;
        recognition.maxAlternatives = 1;

        recognition.onstart = () => {
            isRecording = true;
            updateMicUI();
            document.getElementById("mic-status-text").textContent = "🎙️ Listening... Please read the paragraph aloud in Japanese.";
        };

        recognition.onresult = (event) => {
            let interim = "";
            let final = "";

            for (let i = 0; i < event.results.length; i++) {
                const transcript = event.results[i][0].transcript;
                if (event.results[i].isFinal) {
                    final += transcript;
                } else {
                    interim += transcript;
                }
            }

            recognizedTranscript = final || interim;
            const box = document.getElementById("transcription-box");
            if (box) {
                box.textContent = recognizedTranscript;
                updateCharCount(recognizedTranscript.length);
            }
            document.getElementById("btn-check-speaking").disabled = !recognizedTranscript.trim();
        };

        recognition.onerror = (event) => {
            console.warn("Speech recognition error:", event.error);
            isRecording = false;
            updateMicUI();
            if (event.error === 'not-allowed') {
                App.showToast("Microphone access was blocked. Please allow mic permissions in your browser bar.", "error");
            } else if (event.error === 'no-speech') {
                document.getElementById("mic-status-text").textContent = "No speech detected. Click mic to try again.";
            } else {
                document.getElementById("mic-status-text").textContent = `Error: ${event.error}. You can also type speech into the box.`;
            }
        };

        recognition.onend = () => {
            isRecording = false;
            updateMicUI();
            if (recognizedTranscript.trim()) {
                document.getElementById("mic-status-text").textContent = "Recording finished. Click 'Check Accuracy' to evaluate your reading!";
            } else {
                document.getElementById("mic-status-text").textContent = "Ready. Click the microphone button and read aloud.";
            }
        };
    }

    function toggleMicrophone() {
        if (!recognition) {
            initSpeechRecognition();
        }

        if (!recognition) {
            App.showToast("Microphone API not available. Type or paste your spoken reading in the text area below.", "info");
            return;
        }

        if (isRecording) {
            recognition.stop();
            isRecording = false;
            updateMicUI();
        } else {
            try {
                // Keep existing text or clear if user prefers
                recognizedTranscript = "";
                document.getElementById("transcription-box").textContent = "";
                updateCharCount(0);
                recognition.start();
            } catch (e) {
                console.error("Mic start failed:", e);
                recognition.stop();
            }
        }
    }

    function updateMicUI() {
        const btn = document.getElementById("btn-mic-toggle");
        const icon = document.getElementById("mic-icon");
        const indicator = document.getElementById("mic-indicator");
        const heading = document.getElementById("mic-action-heading");

        if (isRecording) {
            btn.classList.add("recording");
            icon.className = "fa-solid fa-stop";
            indicator.classList.add("recording");
            heading.textContent = "Listening... (Click to Stop)";
        } else {
            btn.classList.remove("recording");
            icon.className = "fa-solid fa-microphone";
            indicator.classList.remove("recording");
            heading.textContent = "Press to Start Speaking";
        }
    }

    function updateCharCount(count) {
        document.getElementById("transcript-char-count").textContent = `${count} characters`;
        const checkBtn = document.getElementById("btn-check-speaking");
        if (checkBtn) {
            checkBtn.disabled = count === 0;
        }
    }

    // --- Passages Handling ---
    function initPassages(items) {
        passages = items || [];
        currentPassageIndex = 0;
        renderPassageTabs();
        loadCurrentPassage();
    }

    function renderPassageTabs() {
        const container = document.getElementById("passage-selector-tabs");
        if (!container) return;

        if (passages.length === 0) {
            container.innerHTML = `<span style="font-size: 0.85rem; color: #64748b;">No speaking passages available for this level yet. Click "+ Add Passage" above to create one!</span>`;
            document.getElementById("passage-display-box").innerHTML = "No passage selected.";
            document.getElementById("speaking-passage-title").textContent = "Speaking Practice";
            return;
        }

        container.innerHTML = passages.map((p, idx) => `
            <button class="passage-tab-btn ${idx === currentPassageIndex ? 'active' : ''}" 
                    onclick="Speaking.selectPassage(${idx})">
                <i class="fa-solid fa-book-bookmark"></i> ${p.title}
            </button>
        `).join("");
    }

    function selectPassage(index) {
        currentPassageIndex = index;
        renderPassageTabs();
        loadCurrentPassage();
    }

    function loadCurrentPassage() {
        if (!passages || passages.length === 0) return;
        const p = passages[currentPassageIndex];

        document.getElementById("speaking-passage-title").textContent = p.title;

        // Render passage text with furigana or plain
        renderPassageText(p);

        // Translation
        document.getElementById("passage-translation-text").textContent = p.english_translation || "No translation provided.";

        // Key vocabulary tags
        const tagsContainer = document.getElementById("passage-vocab-tags");
        if (p.vocabulary_notes && p.vocabulary_notes.length > 0) {
            tagsContainer.innerHTML = p.vocabulary_notes.map(v => `
                <span class="vocab-note-tag">${v}</span>
            `).join("");
        } else {
            tagsContainer.innerHTML = "";
        }

        // Reset evaluation card & transcription
        document.getElementById("evaluation-card").classList.add("hidden");
        clearTranscript();
    }

    function renderPassageText(p) {
        const box = document.getElementById("passage-display-box");
        if (!box) return;

        // If furigana text is provided and contains ruby tags
        if (p.furigana_text && p.furigana_text.includes("<ruby>")) {
            box.innerHTML = p.furigana_text;
        } else {
            box.textContent = p.target_text;
        }

        if (!isFuriganaVisible) {
            box.classList.add("hide-furigana");
        } else {
            box.classList.remove("hide-furigana");
        }
    }

    function toggleFurigana() {
        isFuriganaVisible = !isFuriganaVisible;
        const box = document.getElementById("passage-display-box");
        const btnText = document.getElementById("furigana-toggle-text");

        if (isFuriganaVisible) {
            box.classList.remove("hide-furigana");
            btnText.textContent = "Hide Furigana";
        } else {
            box.classList.add("hide-furigana");
            btnText.textContent = "Show Furigana";
        }
    }

    function toggleTranslation() {
        isTranslationVisible = !isTranslationVisible;
        const drawer = document.getElementById("passage-translation-drawer");
        const chevron = document.getElementById("translation-chevron");

        if (isTranslationVisible) {
            drawer.classList.remove("hidden");
            chevron.className = "fa-solid fa-chevron-up";
        } else {
            drawer.classList.add("hidden");
            chevron.className = "fa-solid fa-chevron-down";
        }
    }

    // --- Audio Controls ---
    function playNativeReading() {
        if (!passages || passages.length === 0) return;
        const p = passages[currentPassageIndex];
        const btn = document.getElementById("btn-speak-passage");
        const originalText = btn.innerHTML;

        btn.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Reading aloud...`;
        App.speakJapanese(p.target_text, null, () => {
            btn.innerHTML = originalText;
        });
    }

    function stopAudio() {
        if ('speechSynthesis' in window) {
            window.speechSynthesis.cancel();
        }
        const btn = document.getElementById("btn-speak-passage");
        if (btn) {
            btn.innerHTML = `<i class="fa-solid fa-circle-play"></i> <span>Listen to Native Audio</span>`;
        }
    }

    function clearTranscript() {
        recognizedTranscript = "";
        const box = document.getElementById("transcription-box");
        if (box) box.textContent = "";
        updateCharCount(0);
        document.getElementById("evaluation-card").classList.add("hidden");
    }

    // --- Accuracy Evaluation & Diff ---
    async function evaluateSpeech() {
        const box = document.getElementById("transcription-box");
        const spokenText = box.textContent.trim();

        if (!spokenText) {
            App.showToast("Please speak or enter text first before checking accuracy", "info");
            return;
        }

        if (!passages || passages.length === 0) return;
        const targetText = passages[currentPassageIndex].target_text;

        try {
            const res = await fetch("/api/check-speech", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ target: targetText, spoken: spokenText })
            });
            const result = await res.json();
            displayEvaluationResult(result, targetText, spokenText);
        } catch (err) {
            console.error("Evaluation error:", err);
            App.showToast("Failed to verify speech accuracy", "error");
        }
    }

    function displayEvaluationResult(result, targetText, spokenText) {
        const card = document.getElementById("evaluation-card");
        card.classList.remove("hidden");

        // Accuracy score
        document.getElementById("eval-score-number").textContent = `${result.accuracy}%`;

        // Grade Badge
        const badge = document.getElementById("eval-grade-badge");
        badge.className = `eval-grade-badge ${result.badge_color}`;
        badge.textContent = result.grade;

        // Feedback message
        document.getElementById("eval-feedback-msg").textContent = result.message;

        // Sound effect based on score
        if (result.accuracy >= 80) {
            App.playSound("win");
        } else if (result.accuracy >= 50) {
            App.playSound("correct");
        } else {
            App.playSound("wrong");
        }

        // Render Diff Breakdown
        renderDiffOutput(targetText, spokenText);

        // Scroll smoothly to evaluation card
        card.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }

    function renderDiffOutput(target, spoken) {
        const outputBox = document.getElementById("diff-output-box");
        if (!outputBox) return;

        // Clean spoken words for comparison
        const cleanSpoken = spoken.replace(/[\s\u3000\u3001\u3002、。！？!?・\.,]+/g, '');

        // Tokenize target into sentence segments or character blocks
        const sentences = target.split(/([。！？])/).filter(Boolean);
        let diffHtml = "";

        // Break sentences into chunks
        sentences.forEach(seg => {
            if (seg === "。" || seg === "！" || seg === "？") {
                diffHtml += seg + "<br>";
                return;
            }

            // Word or phrase matching
            let i = 0;
            while (i < seg.length) {
                // Try matching 4-char, 3-char, 2-char, 1-char
                let matched = false;
                for (let len = Math.min(4, seg.length - i); len >= 1; len--) {
                    const sub = seg.substr(i, len);
                    if (cleanSpoken.includes(sub)) {
                        diffHtml += `<span class="matched">${sub}</span>`;
                        i += len;
                        matched = true;
                        break;
                    }
                }
                if (!matched) {
                    diffHtml += `<span class="unmatched">${seg[i]}</span>`;
                    i++;
                }
            }
        });

        outputBox.innerHTML = diffHtml;
    }

    // Transcription box input listener
    window.addEventListener("DOMContentLoaded", () => {
        initSpeechRecognition();

        const box = document.getElementById("transcription-box");
        if (box) {
            box.addEventListener("input", (e) => {
                const count = e.target.textContent.trim().length;
                updateCharCount(count);
            });
        }
    });

    return {
        initPassages,
        selectPassage,
        toggleFurigana,
        toggleTranslation,
        playNativeReading,
        stopAudio,
        toggleMicrophone,
        clearTranscript,
        evaluateSpeech
    };
})();
