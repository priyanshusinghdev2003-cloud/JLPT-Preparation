/**
 * 日本語道場 (Nihongo Dojo) - Main Application Logic
 * Audio Engine, Navigation, CRUD, Card Rendering & State Management
 */

const App = (() => {
    // App State
    let currentLevel = "N5";
    let levels = [];
    let vocabList = [];
    let kanjiList = [];
    let grammarList = [];
    let speakingList = [];

    // Theme (Dark / Light Mode)
    const THEME_STORAGE_KEY = "jlpt_theme";

    function initTheme() {
        const saved = localStorage.getItem(THEME_STORAGE_KEY) || "light";
        applyTheme(saved);
    }

    function applyTheme(theme) {
        const isDark = theme === "dark";
        if (isDark) {
            document.documentElement.setAttribute("data-theme", "dark");
        } else {
            document.documentElement.removeAttribute("data-theme");
        }
        const icon = document.getElementById("theme-toggle-icon");
        const label = document.getElementById("theme-toggle-label");
        if (icon) {
            icon.className = isDark ? "fa-solid fa-sun" : "fa-solid fa-moon";
        }
        if (label) {
            label.textContent = isDark ? "Light" : "Dark";
        }
    }

    function toggleTheme() {
        const isDark = document.documentElement.getAttribute("data-theme") === "dark";
        const next = isDark ? "light" : "dark";
        localStorage.setItem(THEME_STORAGE_KEY, next);
        applyTheme(next);
        showToast(next === "dark" ? "Dark Mode enabled 🌙" : "Light Mode enabled ☀️", "info");
    }

    // Lazy Loading State (50 cards per batch)
    const PAGE_SIZE = 50;
    const lazyState = {
        vocab: { items: [], renderedCount: 0 },
        kanji: { items: [], renderedCount: 0 },
        grammar: { items: [], renderedCount: 0 }
    };
    let lazyObserver = null;

    function initLazyObserver() {
        if (!("IntersectionObserver" in window)) return;
        lazyObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (!entry.isIntersecting) return;
                const type = entry.target.getAttribute("data-lazy-type");
                if (type && lazyState[type] && lazyState[type].renderedCount < lazyState[type].items.length) {
                    loadMoreCards(type);
                }
            });
        }, { rootMargin: "250px" });
    }

    // TTS Audio Settings
    let ttsSpeed = 1.0;
    const ttsSpeeds = [0.8, 1.0, 1.2];
    let selectedJaVoice = null;
    let currentUtterance = null;

    // Web Audio Synthesizer for instant game sound effects
    let audioCtx = null;

    function initAudioContext() {
        if (!audioCtx) {
            const AudioContextClass = window.AudioContext || window.webkitAudioContext;
            if (AudioContextClass) {
                audioCtx = new AudioContextClass();
            }
        }
    }

    function playSound(type) {
        try {
            initAudioContext();
            if (!audioCtx) return;
            if (audioCtx.state === 'suspended') {
                audioCtx.resume();
            }
            const now = audioCtx.currentTime;
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.connect(gain);
            gain.connect(audioCtx.destination);

            if (type === 'correct') {
                // High pleasant chime
                osc.type = 'sine';
                osc.frequency.setValueAtTime(587.33, now); // D5
                osc.frequency.exponentialRampToValueAtTime(880, now + 0.15); // A5
                gain.gain.setValueAtTime(0.2, now);
                gain.gain.exponentialRampToValueAtTime(0.01, now + 0.35);
                osc.start(now);
                osc.stop(now + 0.35);
            } else if (type === 'wrong') {
                // Low soft buzz
                osc.type = 'sawtooth';
                osc.frequency.setValueAtTime(220, now);
                osc.frequency.linearRampToValueAtTime(150, now + 0.25);
                gain.gain.setValueAtTime(0.2, now);
                gain.gain.exponentialRampToValueAtTime(0.01, now + 0.3);
                osc.start(now);
                osc.stop(now + 0.3);
            } else if (type === 'win') {
                // Little fanfare chord
                [523.25, 659.25, 783.99, 1046.50].forEach((freq, i) => {
                    const o = audioCtx.createOscillator();
                    const g = audioCtx.createGain();
                    o.connect(g);
                    g.connect(audioCtx.destination);
                    o.frequency.value = freq;
                    const startTime = now + (i * 0.08);
                    g.gain.setValueAtTime(0.18, startTime);
                    g.gain.exponentialRampToValueAtTime(0.01, startTime + 0.4);
                    o.start(startTime);
                    o.stop(startTime + 0.45);
                });
            }
        } catch (e) {
            console.warn("Audio effect error:", e);
        }
    }

    // TTS Voice Setup
    function loadVoices() {
        if (!('speechSynthesis' in window)) {
            const badge = document.getElementById("voice-indicator");
            if (badge) badge.innerHTML = '<span class="status-dot"></span> TTS Unavailable';
            return;
        }

        const voices = window.speechSynthesis.getVoices();
        // Priority for natural Japanese voices
        selectedJaVoice = voices.find(v => v.lang.startsWith("ja") && (v.name.includes("Google") || v.name.includes("Natural") || v.name.includes("Nanami") || v.name.includes("Kyoko"))) 
            || voices.find(v => v.lang.startsWith("ja")) 
            || voices.find(v => v.lang.includes("JP"));

        const badge = document.getElementById("voice-indicator");
        if (badge) {
            if (selectedJaVoice) {
                badge.innerHTML = `<span class="status-dot online"></span> ${selectedJaVoice.name.split(' ')[0]} Ready`;
            } else {
                badge.innerHTML = `<span class="status-dot online"></span> ja-JP Fallback`;
            }
        }
    }

    if ('speechSynthesis' in window) {
        window.speechSynthesis.onvoiceschanged = loadVoices;
    }

    function speakJapanese(text, onStart, onEnd) {
        if (!('speechSynthesis' in window)) {
            showToast("Speech synthesis not supported in this browser.", "error");
            return;
        }
        if (!text) return;

        window.speechSynthesis.cancel(); // Stop any ongoing speech

        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = "ja-JP";
        utterance.rate = ttsSpeed;
        if (selectedJaVoice) {
            utterance.voice = selectedJaVoice;
        }

        utterance.onstart = () => {
            if (onStart) onStart();
        };

        utterance.onend = () => {
            if (onEnd) onEnd();
        };

        utterance.onerror = (e) => {
            console.warn("TTS Error:", e);
            if (onEnd) onEnd();
        };

        currentUtterance = utterance;
        window.speechSynthesis.speak(utterance);
    }

    function toggleTTSSpeed() {
        const nextIdx = (ttsSpeeds.indexOf(ttsSpeed) + 1) % ttsSpeeds.length;
        ttsSpeed = ttsSpeeds[nextIdx];
        document.getElementById("tts-speed-label").textContent = `${ttsSpeed.toFixed(1)}x Speed`;
        showToast(`Japanese voice speed set to ${ttsSpeed}x`);
    }

    // --- Toast Notifications ---
    function showToast(message, type = "info") {
        const container = document.getElementById("toast-container");
        if (!container) return;
        const toast = document.createElement("div");
        toast.className = `toast ${type}`;
        toast.innerHTML = `<i class="fa-solid fa-${type === 'error' ? 'circle-exclamation' : (type === 'success' ? 'circle-check' : 'circle-info')}"></i> <span>${message}</span>`;
        container.appendChild(toast);
        setTimeout(() => {
            toast.style.opacity = '0';
            setTimeout(() => toast.remove(), 300);
        }, 3200);
    }

    // --- Data Loading ---
    async function loadLevels() {
        try {
            const res = await fetch("/api/levels");
            levels = await res.json();
            renderLevelPills();
            updateLevelBanner();
            loadAllCurrentData();
        } catch (err) {
            console.error("Error loading levels:", err);
            showToast("Failed to load levels from server", "error");
        }
    }

    // --- LocalStorage "Remembered / Learned" Store ---
    const STORAGE_KEY = "jlpt_learned_items";

    function getLearnedStore() {
        try {
            const raw = localStorage.getItem(STORAGE_KEY);
            if (!raw) return { vocab: [], kanji: [], grammar: [] };
            const parsed = JSON.parse(raw);
            return {
                vocab: Array.isArray(parsed.vocab) ? parsed.vocab : [],
                kanji: Array.isArray(parsed.kanji) ? parsed.kanji : [],
                grammar: Array.isArray(parsed.grammar) ? parsed.grammar : []
            };
        } catch (e) {
            return { vocab: [], kanji: [], grammar: [] };
        }
    }

    function saveLearnedStore(store) {
        try {
            localStorage.setItem(STORAGE_KEY, JSON.stringify(store));
        } catch (e) {
            console.error("Storage save failed:", e);
        }
    }

    function isLearned(type, id) {
        const store = getLearnedStore();
        return (store[type] || []).includes(id);
    }

    function toggleLearned(type, id) {
        const store = getLearnedStore();
        if (!store[type]) store[type] = [];
        const idx = store[type].indexOf(id);
        const wasLearned = idx !== -1;
        if (wasLearned) {
            store[type].splice(idx, 1);
            showToast("Marked as to learn", "info");
        } else {
            store[type].push(id);
            playSound("correct");
            showToast("Marked as Learned! 覚え済み ✓", "success");
        }
        saveLearnedStore(store);

        // Update stats and either update card in-place (for 'all' filter) or re-filter
        if ((currentFilters[type] || 'all') === 'all') {
            updateLearnedStats(type);
            const cardEl = document.querySelector(`[data-item-type="${type}"][data-item-id="${id}"]`);
            if (cardEl) {
                const nowLearned = !wasLearned;
                cardEl.classList.toggle("is-learned", nowLearned);
                const btn = cardEl.querySelector(".btn-learned-toggle");
                if (btn) {
                    btn.classList.toggle("learned", nowLearned);
                    btn.title = nowLearned ? "Click to mark as to learn" : "Click to mark as remembered / learned";
                    btn.innerHTML = `<i class="fa-solid fa-${nowLearned ? 'circle-check' : 'bookmark'}"></i> ${nowLearned ? 'Learned ✓' : 'Mark Learned'}`;
                }
            }
        } else {
            applyFilters(type);
        }
    }

    // --- Filter State & Progress Calculation ---
    const currentFilters = {
        vocab: 'all',
        kanji: 'all',
        grammar: 'all'
    };

    function setFilter(type, filter) {
        currentFilters[type] = filter;
        document.querySelectorAll(`.filter-pill-group button[id^="filter-btn-${type}"]`).forEach(btn => btn.classList.remove("active"));
        document.getElementById(`filter-btn-${type}-${filter}`)?.classList.add("active");
        applyFilters(type);
    }

    function applyFilters(type) {
        const filter = currentFilters[type] || 'all';
        if (type === 'vocab') {
            const q = (document.getElementById("vocab-search")?.value || "").toLowerCase().trim();
            const filtered = vocabList.filter(item => {
                const matchesSearch = !q || item.word.toLowerCase().includes(q) || item.reading.toLowerCase().includes(q) || item.meaning.toLowerCase().includes(q);
                const learned = isLearned('vocab', item.id);
                if (filter === 'learned') return matchesSearch && learned;
                if (filter === 'unlearned') return matchesSearch && !learned;
                return matchesSearch;
            });
            renderVocabCards(filtered);
            updateLearnedStats('vocab');
        } else if (type === 'kanji') {
            const q = (document.getElementById("kanji-search")?.value || "").toLowerCase().trim();
            const filtered = kanjiList.filter(item => {
                const matchesSearch = !q || item.character.toLowerCase().includes(q) || item.onyomi.toLowerCase().includes(q) || item.kunyomi.toLowerCase().includes(q) || item.meaning.toLowerCase().includes(q);
                const learned = isLearned('kanji', item.id);
                if (filter === 'learned') return matchesSearch && learned;
                if (filter === 'unlearned') return matchesSearch && !learned;
                return matchesSearch;
            });
            renderKanjiCards(filtered);
            updateLearnedStats('kanji');
        } else if (type === 'grammar') {
            const q = (document.getElementById("grammar-search")?.value || "").toLowerCase().trim();
            const filtered = grammarList.filter(item => {
                const matchesSearch = !q || item.title.toLowerCase().includes(q) || item.structure.toLowerCase().includes(q) || item.meaning.toLowerCase().includes(q);
                const learned = isLearned('grammar', item.id);
                if (filter === 'learned') return matchesSearch && learned;
                if (filter === 'unlearned') return matchesSearch && !learned;
                return matchesSearch;
            });
            renderGrammarList(filtered);
            updateLearnedStats('grammar');
        }
    }

    function updateLearnedStats(type) {
        let list = [];
        if (type === 'vocab') list = vocabList;
        else if (type === 'kanji') list = kanjiList;
        else if (type === 'grammar') list = grammarList;

        const total = list.length;
        const learnedCount = list.filter(item => isLearned(type, item.id)).length;
        const unlearnedCount = total - learnedCount;
        const pct = total > 0 ? Math.round((learnedCount / total) * 100) : 0;

        const elAll = document.getElementById(`count-${type}-all`);
        const elUnlearned = document.getElementById(`count-${type}-unlearned`);
        const elLearned = document.getElementById(`count-${type}-learned`);
        const elBar = document.getElementById(`progress-${type}-bar`);
        const elText = document.getElementById(`progress-${type}-text`);

        if (elAll) elAll.textContent = total;
        if (elUnlearned) elUnlearned.textContent = unlearnedCount;
        if (elLearned) elLearned.textContent = learnedCount;
        if (elBar) elBar.style.width = `${pct}%`;
        if (elText) elText.textContent = `${pct}% Mastered (${learnedCount}/${total})`;
    }

    function renderLevelPills() {
        const container = document.getElementById("level-pills");
        if (!container) return;
        container.innerHTML = levels.map(lvl => `
            <button class="level-pill ${lvl.code === currentLevel ? 'active' : ''}" 
                    onclick="App.switchLevel('${lvl.code}')">
                ${lvl.code}
            </button>
        `).join("");
    }

    function switchLevel(levelCode) {
        currentLevel = levelCode;
        renderLevelPills();
        updateLevelBanner();
        loadAllCurrentData();
    }

    function updateLevelBanner() {
        const lvl = levels.find(l => l.code === currentLevel) || { code: currentLevel, title: `JLPT ${currentLevel}`, description: "Custom Study Level" };
        document.getElementById("banner-level-code").textContent = lvl.code;
        document.getElementById("banner-level-title").textContent = lvl.title;
        document.getElementById("banner-level-desc").textContent = lvl.description || "Level study materials";
    }

    async function loadAllCurrentData() {
        await Promise.all([
            loadVocab(),
            loadKanji(),
            loadGrammar(),
            loadSpeaking()
        ]);
    }

    // --- Load Vocabulary ---
    async function loadVocab() {
        try {
            const res = await fetch(`/api/vocab?level=${currentLevel}`);
            vocabList = await res.json();
            document.getElementById("badge-vocab-count").textContent = vocabList.length;
            applyFilters('vocab');
        } catch (err) {
            console.error(err);
        }
    }

    function buildVocabCardHtml(item) {
        const isItemLearned = isLearned('vocab', item.id);
        const sentencesHtml = (item.sentences || []).map((s) => `
            <div class="sentence-item">
                <div class="sentence-jp-row">
                    <span class="sentence-jp">${s.japanese}</span>
                    <button class="btn-audio-circle" onclick="App.speakAudio('${s.japanese.replace(/'/g, "\\'")}', this)" title="Speak sentence">
                        <i class="fa-solid fa-volume-high"></i>
                    </button>
                </div>
                ${s.reading ? `<span class="sentence-reading">${s.reading}</span>` : ''}
                <span class="sentence-en">${s.english}</span>
            </div>
        `).join("");

        return `
            <div class="card vocab-card ${isItemLearned ? 'is-learned' : ''}" data-item-type="vocab" data-item-id="${item.id}">
                <div class="card-header">
                    <div class="vocab-main">
                        <span class="vocab-word">${item.word}</span>
                        <span class="vocab-reading">【${item.reading}】</span>
                        <span class="card-learned-ribbon"><i class="fa-solid fa-check"></i> Learned</span>
                    </div>
                    <div style="display: flex; gap: 6px; align-items: center;">
                        <button class="btn-learned-toggle ${isItemLearned ? 'learned' : ''}" 
                                onclick="App.toggleLearned('vocab', ${item.id})" 
                                title="${isItemLearned ? 'Click to mark as to learn' : 'Click to mark as remembered / learned'}">
                            <i class="fa-solid fa-${isItemLearned ? 'circle-check' : 'bookmark'}"></i> 
                            ${isItemLearned ? 'Learned ✓' : 'Mark Learned'}
                        </button>
                        <button class="btn-audio-circle" onclick="App.speakAudio('${item.word.replace(/'/g, "\\'")}', this)" title="Speak word">
                            <i class="fa-solid fa-volume-high"></i>
                        </button>
                        <button class="btn-ghost-sm" onclick="App.deleteVocab(${item.id})" title="Delete word">
                            <i class="fa-solid fa-trash-can"></i>
                        </button>
                    </div>
                </div>
                <div class="vocab-meaning">${item.meaning}</div>

                <div class="sentences-list">
                    ${sentencesHtml}
                </div>
            </div>
        `;
    }

    function renderVocabCards(items) {
        const grid = document.getElementById("vocab-grid");
        const empty = document.getElementById("vocab-empty");
        if (!grid) return;

        lazyState.vocab = { items: items || [], renderedCount: 0 };
        grid.innerHTML = "";

        if (!items || items.length === 0) {
            empty.classList.remove("hidden");
            updateLazyFooter("vocab");
            return;
        }
        empty.classList.add("hidden");
        loadMoreCards("vocab");
    }

    // --- Load Kanji ---
    async function loadKanji() {
        try {
            const res = await fetch(`/api/kanji?level=${currentLevel}`);
            kanjiList = await res.json();
            document.getElementById("badge-kanji-count").textContent = kanjiList.length;
            applyFilters('kanji');
        } catch (err) {
            console.error(err);
        }
    }

    function buildKanjiCardHtml(item) {
        const isItemLearned = isLearned('kanji', item.id);
        const compoundsHtml = (item.compounds || []).map(c => `
            <div class="compound-item">
                <div class="compound-header">
                    <div class="c-word-group">
                        <span class="c-word">${c.word}</span>
                        <span class="c-reading">(${c.reading})</span>
                        <span class="c-meaning">— ${c.meaning}</span>
                    </div>
                    <button class="btn-audio-circle" onclick="App.speakAudio('${c.word.replace(/'/g, "\\'")}', this)" title="Speak compound">
                        <i class="fa-solid fa-volume-high"></i>
                    </button>
                </div>
                ${c.sentence ? `
                    <div class="c-sentence">
                        ${c.sentence} 
                        <button class="btn-ghost-sm" style="padding: 2px 4px; font-size: 0.75rem;" onclick="App.speakAudio('${c.sentence.replace(/'/g, "\\'")}', this)">
                            <i class="fa-solid fa-volume-high"></i>
                        </button>
                        <br><small style="color: #64748b;">${c.sentence_en || ''}</small>
                    </div>
                ` : ''}
            </div>
        `).join("");

        return `
            <div class="card kanji-card ${isItemLearned ? 'is-learned' : ''}" data-item-type="kanji" data-item-id="${item.id}">
                <div class="kanji-card-top">
                    <div class="kanji-char-box">
                        <span>${item.character}</span>
                    </div>
                    <div class="kanji-info">
                        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                            <div>
                                <h3 class="kanji-meaning-title">${item.meaning}</h3>
                                <span class="card-learned-ribbon"><i class="fa-solid fa-check"></i> Learned</span>
                            </div>
                            <div style="display: flex; gap: 6px; align-items: center;">
                                <button class="btn-learned-toggle ${isItemLearned ? 'learned' : ''}" 
                                        onclick="App.toggleLearned('kanji', ${item.id})" 
                                        title="${isItemLearned ? 'Click to mark as to learn' : 'Click to mark as remembered / learned'}">
                                    <i class="fa-solid fa-${isItemLearned ? 'circle-check' : 'bookmark'}"></i> 
                                    ${isItemLearned ? 'Learned ✓' : 'Mark Learned'}
                                </button>
                                <button class="btn-audio-circle" onclick="App.speakAudio('${item.character}', this)" title="Speak kanji">
                                    <i class="fa-solid fa-volume-high"></i>
                                </button>
                                <button class="btn-ghost-sm" onclick="App.deleteKanji(${item.id})" title="Delete kanji">
                                    <i class="fa-solid fa-trash-can"></i>
                                </button>
                            </div>
                        </div>
                        <div class="reading-tag-row">
                            <div class="reading-pill">
                                <span class="pill-lbl on">ON</span>
                                <span>${item.onyomi || '—'}</span>
                            </div>
                            <div class="reading-pill">
                                <span class="pill-lbl kun">KUN</span>
                                <span>${item.kunyomi || '—'}</span>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="compounds-section">
                    <h4>Key Compounds (熟語) & Sentences:</h4>
                    ${compoundsHtml}
                </div>
            </div>
        `;
    }

    function renderKanjiCards(items) {
        const grid = document.getElementById("kanji-grid");
        const empty = document.getElementById("kanji-empty");
        if (!grid) return;

        lazyState.kanji = { items: items || [], renderedCount: 0 };
        grid.innerHTML = "";

        if (!items || items.length === 0) {
            empty.classList.remove("hidden");
            updateLazyFooter("kanji");
            return;
        }
        empty.classList.add("hidden");
        loadMoreCards("kanji");
    }

    // --- Load Grammar ---
    async function loadGrammar() {
        try {
            const res = await fetch(`/api/grammar?level=${currentLevel}`);
            grammarList = await res.json();
            document.getElementById("badge-grammar-count").textContent = grammarList.length;
            applyFilters('grammar');
        } catch (err) {
            console.error(err);
        }
    }

    function buildGrammarCardHtml(item) {
        const isItemLearned = isLearned('grammar', item.id);
        const sentencesHtml = (item.sentences || []).map(s => `
            <div class="sentence-item">
                <div class="sentence-jp-row">
                    <span class="sentence-jp">${s.japanese}</span>
                    <button class="btn-audio-circle" onclick="App.speakAudio('${s.japanese.replace(/'/g, "\\'")}', this)" title="Speak example sentence">
                        <i class="fa-solid fa-volume-high"></i>
                    </button>
                </div>
                ${s.reading ? `<span class="sentence-reading">${s.reading}</span>` : ''}
                <span class="sentence-en">${s.english}</span>
            </div>
        `).join("");

        return `
            <div class="grammar-card ${isItemLearned ? 'is-learned' : ''}" data-item-type="grammar" data-item-id="${item.id}">
                <div class="grammar-header">
                    <div style="display: flex; align-items: center; gap: 10px;">
                        <h3 class="grammar-title">${item.title}</h3>
                        <span class="card-learned-ribbon"><i class="fa-solid fa-check"></i> Learned</span>
                    </div>
                    <div style="display: flex; gap: 6px; align-items: center;">
                        <button class="btn-learned-toggle ${isItemLearned ? 'learned' : ''}" 
                                onclick="App.toggleLearned('grammar', ${item.id})" 
                                title="${isItemLearned ? 'Click to mark as to learn' : 'Click to mark as remembered / learned'}">
                            <i class="fa-solid fa-${isItemLearned ? 'circle-check' : 'bookmark'}"></i> 
                            ${isItemLearned ? 'Learned ✓' : 'Mark Learned'}
                        </button>
                        <button class="btn-audio-circle" onclick="App.speakAudio('${item.title.replace(/〜/g, '').replace(/'/g, "\\'")}', this)" title="Speak grammar pattern">
                            <i class="fa-solid fa-volume-high"></i>
                        </button>
                        <button class="btn-ghost-sm" onclick="App.deleteGrammar(${item.id})" title="Delete grammar point">
                            <i class="fa-solid fa-trash-can"></i>
                        </button>
                    </div>
                </div>
                <div class="grammar-structure-badge"><i class="fa-solid fa-link"></i> ${item.structure}</div>
                <p class="grammar-meaning-desc">${item.meaning}</p>

                <div class="sentences-list">
                    <h4 style="font-size: 0.82rem; text-transform: uppercase; color: #64748b; margin-bottom: 6px;">Example Sentences:</h4>
                    ${sentencesHtml}
                </div>
            </div>
        `;
    }

    function renderGrammarList(items) {
        const list = document.getElementById("grammar-list");
        const empty = document.getElementById("grammar-empty");
        if (!list) return;

        lazyState.grammar = { items: items || [], renderedCount: 0 };
        list.innerHTML = "";

        if (!items || items.length === 0) {
            empty.classList.remove("hidden");
            updateLazyFooter("grammar");
            return;
        }
        empty.classList.add("hidden");
        loadMoreCards("grammar");
    }

    function loadMoreCards(type) {
        const state = lazyState[type];
        if (!state || state.renderedCount >= state.items.length) {
            updateLazyFooter(type);
            return;
        }

        const containerId = type === "vocab" ? "vocab-grid" : (type === "kanji" ? "kanji-grid" : "grammar-list");
        const container = document.getElementById(containerId);
        if (!container) return;

        const nextEnd = Math.min(state.renderedCount + PAGE_SIZE, state.items.length);
        const batch = state.items.slice(state.renderedCount, nextEnd);

        const builder = type === "vocab" ? buildVocabCardHtml : (type === "kanji" ? buildKanjiCardHtml : buildGrammarCardHtml);
        container.insertAdjacentHTML("beforeend", batch.map(builder).join(""));
        state.renderedCount = nextEnd;

        updateLazyFooter(type);
    }

    function updateLazyFooter(type) {
        const footer = document.getElementById(`${type}-load-more`);
        if (!footer) return;
        const state = lazyState[type];
        const total = state.items.length;
        const shown = state.renderedCount;

        if (total === 0 || shown >= total) {
            if (lazyObserver) lazyObserver.unobserve(footer);
            if (total > PAGE_SIZE && shown >= total) {
                footer.classList.remove("hidden");
                footer.innerHTML = `<span class="lazy-load-status">All ${total} cards loaded ✓</span>`;
            } else {
                footer.classList.add("hidden");
                footer.innerHTML = "";
            }
            return;
        }

        const remaining = total - shown;
        const nextBatch = Math.min(PAGE_SIZE, remaining);
        footer.setAttribute("data-lazy-type", type);
        footer.classList.remove("hidden");
        footer.innerHTML = `
            <span class="lazy-load-status">Showing ${shown} of ${total} cards</span>
            <button class="btn-load-more" onclick="App.loadMoreCards('${type}')">
                <i class="fa-solid fa-angles-down"></i> Load Next ${nextBatch} (${remaining} remaining)
            </button>
        `;
        if (lazyObserver) {
            lazyObserver.observe(footer);
        }
    }

    // --- Load Speaking Lessons ---
    async function loadSpeaking() {
        try {
            const res = await fetch(`/api/speaking?level=${currentLevel}`);
            speakingList = await res.json();
            Speaking.initPassages(speakingList);
        } catch (err) {
            console.error(err);
        }
    }

    // --- Audio Helper for Buttons ---
    function speakAudio(text, btnElement) {
        if (!text) return;
        if (btnElement) {
            btnElement.classList.add("playing");
        }
        speakJapanese(text, null, () => {
            if (btnElement) {
                btnElement.classList.remove("playing");
            }
        });
    }

    function speakAllVisibleVocab() {
        if (!vocabList || vocabList.length === 0) return;
        const allWords = vocabList.map(v => v.word).join("、 ");
        speakJapanese(allWords);
        showToast("Playing all visible vocabulary");
    }

    // --- Deletions ---
    async function deleteVocab(id) {
        if (!confirm("Are you sure you want to delete this vocabulary item?")) return;
        await fetch(`/api/vocab/${id}`, { method: 'DELETE' });
        showToast("Vocabulary removed", "info");
        loadVocab();
    }

    async function deleteKanji(id) {
        if (!confirm("Are you sure you want to delete this Kanji entry?")) return;
        await fetch(`/api/kanji/${id}`, { method: 'DELETE' });
        showToast("Kanji removed", "info");
        loadKanji();
    }

    async function deleteGrammar(id) {
        if (!confirm("Are you sure you want to delete this grammar point?")) return;
        await fetch(`/api/grammar/${id}`, { method: 'DELETE' });
        showToast("Grammar point removed", "info");
        loadGrammar();
    }

    // --- Navigation Tabs ---
    function initNavigation() {
        const tabs = document.querySelectorAll(".nav-tab");
        tabs.forEach(tab => {
            tab.addEventListener("click", () => {
                tabs.forEach(t => t.classList.remove("active"));
                tab.classList.add("active");
                const targetId = `tab-${tab.dataset.tab}`;
                document.querySelectorAll(".tab-content").forEach(c => c.classList.remove("active"));
                const targetContent = document.getElementById(targetId);
                if (targetContent) {
                    targetContent.classList.add("active");
                }
            });
        });
    }

    // --- Search Filters ---
    function initSearchFilters() {
        const vInput = document.getElementById("vocab-search");
        if (vInput) {
            vInput.addEventListener("input", () => applyFilters('vocab'));
        }

        const kInput = document.getElementById("kanji-search");
        if (kInput) {
            kInput.addEventListener("input", () => applyFilters('kanji'));
        }

        const gInput = document.getElementById("grammar-search");
        if (gInput) {
            gInput.addEventListener("input", () => applyFilters('grammar'));
        }
    }

    // --- Export as PDF / Print Study Sheets ---
    function exportPDF(type) {
        let title = "";
        let tableRowsHtml = "";
        let list = [];

        if (type === 'vocab') {
            list = vocabList;
            title = `JLPT ${currentLevel} Vocabulary Study Sheet`;
            if (!list || list.length === 0) {
                showToast("No vocabulary to export", "info");
                return;
            }
            tableRowsHtml = list.map((item, idx) => {
                const learned = isLearned('vocab', item.id);
                const sents = (item.sentences || []).map(s => `• <b>${s.japanese}</b> (${s.reading || ''})<br>&nbsp;&nbsp;<i>${s.english}</i>`).join("<br>");
                return `
                    <tr>
                        <td style="width: 40px; text-align: center;">${idx + 1}</td>
                        <td style="width: 80px; text-align: center;">
                            <span class="pdf-badge ${learned ? 'learned' : 'unlearned'}">${learned ? 'Learned ✓' : 'To Learn'}</span>
                        </td>
                        <td style="width: 140px; font-weight: bold; font-size: 1.15rem; color: #1e1b4b;">${item.word}</td>
                        <td style="width: 120px; color: #4338ca;">【${item.reading}】</td>
                        <td style="width: 170px; font-weight: 500;">${item.meaning}</td>
                        <td style="font-size: 0.8rem; line-height: 1.5;">${sents || '—'}</td>
                    </tr>
                `;
            }).join("");
        } else if (type === 'kanji') {
            list = kanjiList;
            title = `JLPT ${currentLevel} Kanji Study Sheet`;
            if (!list || list.length === 0) {
                showToast("No kanji to export", "info");
                return;
            }
            tableRowsHtml = list.map((item, idx) => {
                const learned = isLearned('kanji', item.id);
                const compounds = (item.compounds || []).map(c => `• <b>${c.word}</b> (${c.reading}): ${c.meaning}${c.sentence ? `<br>&nbsp;&nbsp;<i>${c.sentence} (${c.sentence_en || ''})</i>` : ''}`).join("<br>");
                return `
                    <tr>
                        <td style="width: 40px; text-align: center;">${idx + 1}</td>
                        <td style="width: 80px; text-align: center;">
                            <span class="pdf-badge ${learned ? 'learned' : 'unlearned'}">${learned ? 'Learned ✓' : 'To Learn'}</span>
                        </td>
                        <td style="width: 70px; font-weight: bold; font-size: 1.8rem; text-align: center; color: #1e1b4b;">${item.character}</td>
                        <td style="width: 150px; font-size: 0.82rem;">
                            <b>On:</b> ${item.onyomi || '—'}<br>
                            <b>Kun:</b> ${item.kunyomi || '—'}
                        </td>
                        <td style="width: 150px; font-weight: 600;">${item.meaning}</td>
                        <td style="font-size: 0.8rem; line-height: 1.5;">${compounds || '—'}</td>
                    </tr>
                `;
            }).join("");
        } else if (type === 'grammar') {
            list = grammarList;
            title = `JLPT ${currentLevel} Grammar Study Sheet`;
            if (!list || list.length === 0) {
                showToast("No grammar to export", "info");
                return;
            }
            tableRowsHtml = list.map((item, idx) => {
                const learned = isLearned('grammar', item.id);
                const sents = (item.sentences || []).map(s => `• <b>${s.japanese}</b><br>&nbsp;&nbsp;<i>${s.english}</i>`).join("<br>");
                return `
                    <tr>
                        <td style="width: 40px; text-align: center;">${idx + 1}</td>
                        <td style="width: 80px; text-align: center;">
                            <span class="pdf-badge ${learned ? 'learned' : 'unlearned'}">${learned ? 'Learned ✓' : 'To Learn'}</span>
                        </td>
                        <td style="width: 160px; font-weight: bold; font-size: 1.15rem; color: #1e1b4b;">${item.title}</td>
                        <td style="width: 160px; font-size: 0.82rem; color: #166534; font-weight: 600;">${item.structure}</td>
                        <td style="width: 180px; font-size: 0.85rem;">${item.meaning}</td>
                        <td style="font-size: 0.8rem; line-height: 1.5;">${sents || '—'}</td>
                    </tr>
                `;
            }).join("");
        }

        const dateStr = new Date().toLocaleDateString('ja-JP', { year: 'numeric', month: 'long', day: 'numeric' });
        const learnedCount = list.filter(item => isLearned(type, item.id)).length;

        const printContent = `
            <div class="pdf-sheet" id="print-sheet-content">
                <div class="pdf-header">
                    <div class="pdf-title">
                        <h1>🌸 日本語道場 (Nihongo Dojo)</h1>
                        <p>${title}</p>
                    </div>
                    <div class="pdf-meta">
                        <div>Level: <b>JLPT ${currentLevel}</b></div>
                        <div>Progress: <b>${learnedCount} / ${list.length} Learned</b> (${Math.round((learnedCount / list.length) * 100)}%)</div>
                        <div>Date: ${dateStr}</div>
                    </div>
                </div>

                <table class="pdf-table">
                    <thead>
                        <tr>
                            <th style="width: 40px; text-align: center;">#</th>
                            <th style="width: 80px; text-align: center;">Status</th>
                            ${type === 'vocab' ? `
                                <th>Word</th>
                                <th>Reading</th>
                                <th>Meaning</th>
                                <th>Example Sentences</th>
                            ` : (type === 'kanji' ? `
                                <th>Kanji</th>
                                <th>Readings (On/Kun)</th>
                                <th>Meaning</th>
                                <th>Compounds & Sentences</th>
                            ` : `
                                <th>Pattern</th>
                                <th>Structure</th>
                                <th>Meaning</th>
                                <th>Example Sentences</th>
                            `)}
                        </tr>
                    </thead>
                    <tbody>
                        ${tableRowsHtml}
                    </tbody>
                </table>
                <div style="font-size: 0.75rem; color: #94a3b8; text-align: center; margin-top: 18px; border-top: 1px solid #e2e8f0; padding-top: 8px;">
                    Generated with 日本語道場 (Nihongo Dojo) Study App • Keep practicing daily!
                </div>
            </div>
        `;

        showToast("Generating PDF study sheet...", "info");

        // Try html2pdf if available
        if (typeof html2pdf !== 'undefined') {
            const tempDiv = document.createElement("div");
            tempDiv.innerHTML = printContent;
            document.body.appendChild(tempDiv);

            const opt = {
                margin: [8, 8, 8, 8],
                filename: `JLPT_${currentLevel}_${type.toUpperCase()}_Study_Sheet.pdf`,
                image: { type: 'jpeg', quality: 0.98 },
                html2canvas: { scale: 2, useCORS: true },
                jsPDF: { unit: 'mm', format: 'a4', orientation: 'landscape' }
            };

            html2pdf().set(opt).from(tempDiv).save().then(() => {
                tempDiv.remove();
                showToast("PDF downloaded successfully! 📄", "success");
            }).catch(err => {
                console.warn("html2pdf failed, falling back to print window:", err);
                tempDiv.remove();
                openPrintWindow(printContent, title);
            });
        } else {
            openPrintWindow(printContent, title);
        }
    }

    function openPrintWindow(htmlContent, title) {
        const win = window.open('', '_blank');
        if (!win) {
            showToast("Pop-up blocked. Please allow pop-ups to print or export PDF.", "error");
            return;
        }
        win.document.write(`
            <!DOCTYPE html>
            <html>
            <head>
                <title>${title}</title>
                <link rel="stylesheet" href="/static/css/style.css">
                <style>
                    body { background: white; margin: 0; padding: 10px; font-family: 'Noto Sans JP', sans-serif; }
                    @page { size: landscape; margin: 8mm; }
                    @media print { .no-print { display: none; } }
                </style>
            </head>
            <body>
                <div class="no-print" style="padding: 10px; background: #eef2ff; border: 1px solid #c7d2fe; border-radius: 8px; margin-bottom: 15px; display: flex; justify-content: space-between; align-items: center;">
                    <span style="font-weight: 600; color: #4338ca;">Select "Save as PDF" in the destination dropdown in the print dialog.</span>
                    <button onclick="window.print()" style="background: #4338ca; color: white; border: none; padding: 8px 16px; border-radius: 6px; font-weight: bold; cursor: pointer;">Print / Save as PDF</button>
                </div>
                ${htmlContent}
                <script>
                    window.onload = function() {
                        setTimeout(function() { window.print(); }, 400);
                    };
                </script>
            </body>
            </html>
        `);
        win.document.close();
    }

    // --- Modal Management ---
    function initModals() {
        document.getElementById("btn-add-level-modal")?.addEventListener("click", () => {
            document.getElementById("modal-add-level").classList.remove("hidden");
        });

        document.getElementById("btn-open-add-item-modal")?.addEventListener("click", () => {
            document.getElementById("modal-add-item").classList.remove("hidden");
        });

        document.getElementById("btn-toggle-tts-speed")?.addEventListener("click", toggleTTSSpeed);
    }

    function closeModals() {
        document.querySelectorAll(".modal-overlay").forEach(m => m.classList.add("hidden"));
    }

    function switchModalType(type) {
        document.querySelectorAll(".modal-tab").forEach(t => t.classList.remove("active"));
        document.querySelector(`.modal-tab[data-type="${type}"]`)?.classList.add("active");

        document.querySelectorAll(".item-form").forEach(f => f.classList.remove("active"));
        document.getElementById(`form-add-${type}`)?.classList.add("active");
    }

    function openAddItemModal(type = 'vocab') {
        document.getElementById("modal-add-item").classList.remove("hidden");
        switchModalType(type);
    }

    // --- Form Submissions ---
    async function handleCreateLevel(e) {
        e.preventDefault();
        const code = document.getElementById("new-level-code").value.trim().toUpperCase();
        const title = document.getElementById("new-level-title").value.trim();
        const desc = document.getElementById("new-level-desc").value.trim();

        try {
            const res = await fetch("/api/levels", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ code, title, description: desc })
            });
            const data = await res.json();
            if (data.error) throw new Error(data.error);

            closeModals();
            e.target.reset();
            showToast(`Level ${code} created successfully!`, "success");
            await loadLevels();
            switchLevel(code);
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    async function handleCreateVocab(e) {
        e.preventDefault();
        const word = document.getElementById("vocab-word").value.trim();
        const reading = document.getElementById("vocab-reading").value.trim();
        const meaning = document.getElementById("vocab-meaning").value.trim();

        const sentences = [];
        const blocks = document.querySelectorAll("#vocab-sentences-wrapper .sentence-input-block");
        blocks.forEach(b => {
            const jp = b.querySelector(".vocab-s-jp").value.trim();
            const rd = b.querySelector(".vocab-s-rd").value.trim();
            const en = b.querySelector(".vocab-s-en").value.trim();
            if (jp && en) {
                sentences.push({ japanese: jp, reading: rd, english: en });
            }
        });

        try {
            const res = await fetch("/api/vocab", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ level: currentLevel, word, reading, meaning, sentences })
            });
            const data = await res.json();
            if (data.error) throw new Error(data.error);

            closeModals();
            e.target.reset();
            showToast(`Vocabulary "${word}" added to ${currentLevel}!`, "success");
            loadVocab();
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    async function handleCreateKanji(e) {
        e.preventDefault();
        const character = document.getElementById("kanji-character").value.trim();
        const meaning = document.getElementById("kanji-meaning").value.trim();
        const onyomi = document.getElementById("kanji-onyomi").value.trim();
        const kunyomi = document.getElementById("kanji-kunyomi").value.trim();

        const compounds = [];
        const blocks = document.querySelectorAll("#kanji-compounds-wrapper .compound-input-block");
        blocks.forEach(b => {
            const cWord = b.querySelector(".k-c-word").value.trim();
            const cRd = b.querySelector(".k-c-reading").value.trim();
            const cMn = b.querySelector(".k-c-meaning").value.trim();
            const cSent = b.querySelector(".k-c-sent")?.value.trim() || "";
            const cSentEn = b.querySelector(".k-c-sent-en")?.value.trim() || "";
            if (cWord && cMn) {
                compounds.push({ word: cWord, reading: cRd, meaning: cMn, sentence: cSent, sentence_en: cSentEn });
            }
        });

        try {
            const res = await fetch("/api/kanji", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ level: currentLevel, character, meaning, onyomi, kunyomi, compounds })
            });
            const data = await res.json();
            if (data.error) throw new Error(data.error);

            closeModals();
            e.target.reset();
            showToast(`Kanji "${character}" added to ${currentLevel}!`, "success");
            loadKanji();
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    async function handleCreateGrammar(e) {
        e.preventDefault();
        const title = document.getElementById("grammar-title").value.trim();
        const structure = document.getElementById("grammar-structure").value.trim();
        const meaning = document.getElementById("grammar-meaning").value.trim();

        const sentences = [];
        const blocks = document.querySelectorAll("#grammar-sentences-wrapper .sentence-input-block");
        blocks.forEach(b => {
            const jp = b.querySelector(".g-s-jp").value.trim();
            const rd = b.querySelector(".g-s-rd").value.trim();
            const en = b.querySelector(".g-s-en").value.trim();
            if (jp && en) {
                sentences.push({ japanese: jp, reading: rd, english: en });
            }
        });

        try {
            const res = await fetch("/api/grammar", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ level: currentLevel, title, structure, meaning, sentences })
            });
            const data = await res.json();
            if (data.error) throw new Error(data.error);

            closeModals();
            e.target.reset();
            showToast(`Grammar point "${title}" added to ${currentLevel}!`, "success");
            loadGrammar();
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    async function handleCreateSpeaking(e) {
        e.preventDefault();
        const title = document.getElementById("speaking-title").value.trim();
        const target_text = document.getElementById("speaking-target-text").value.trim();
        const furigana_text = document.getElementById("speaking-furigana-text").value.trim() || target_text;
        const english_translation = document.getElementById("speaking-english").value.trim();

        try {
            const res = await fetch("/api/speaking", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ level: currentLevel, title, target_text, furigana_text, english_translation })
            });
            const data = await res.json();
            if (data.error) throw new Error(data.error);

            closeModals();
            e.target.reset();
            showToast(`Speaking lesson "${title}" added to ${currentLevel}!`, "success");
            loadSpeaking();
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    // Initialize on window load
    window.addEventListener("DOMContentLoaded", () => {
        initTheme();
        initLazyObserver();
        initNavigation();
        initSearchFilters();
        initModals();
        loadLevels();
        loadVoices();
    });

    return {
        get currentLevel() { return currentLevel; },
        switchLevel,
        toggleTheme,
        loadMoreCards,
        speakAudio,
        speakJapanese,
        playSound,
        speakAllVisibleVocab,
        deleteVocab,
        deleteKanji,
        deleteGrammar,
        openAddItemModal,
        switchModalType,
        closeModals,
        handleCreateLevel,
        handleCreateVocab,
        handleCreateKanji,
        handleCreateGrammar,
        handleCreateSpeaking,
        showToast,
        toggleLearned,
        setFilter,
        exportPDF,
        isLearned
    };
})();
