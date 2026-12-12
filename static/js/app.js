/**
 * 日本語道場 (Nihongo Dojo) - Main Application Logic
 * Audio Engine, Navigation, CRUD, Card Rendering & State Management
 */

const App = (() => {
    // App State
    let currentLevel = "N5";
    let levels = [];
    const LEVEL_STORAGE_KEY = "jlpt_current_level";
    let vocabList = [];
    let favoriteList = [];
    let kanjiList = [];
    let grammarList = [];
    let speakingList = [];
    let currentAccount = null;
    let mongoConfigured = false;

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
        const icon = document.createElement("i");
        icon.className = `fa-solid fa-${type === 'error' ? 'circle-exclamation' : (type === 'success' ? 'circle-check' : 'circle-info')}`;
        const text = document.createElement("span");
        text.textContent = message;
        toast.append(icon, " ", text);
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
            const savedLevel = localStorage.getItem(LEVEL_STORAGE_KEY);
            if (savedLevel && levels.some(level => level.code === savedLevel)) {
                currentLevel = savedLevel;
            } else if (!levels.some(level => level.code === currentLevel) && levels.length) {
                currentLevel = levels[0].code;
            }
            if (levels.some(level => level.code === currentLevel)) {
                localStorage.setItem(LEVEL_STORAGE_KEY, currentLevel);
            }
            renderLevelPills();
            updateLevelBanner();
            if (window.ReadingPractice) window.ReadingPractice.onLevelChange(currentLevel);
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
            const normalizeIds = ids => Array.isArray(ids)
                ? [...new Set(ids.map(id => {
                    if (typeof id === "string" && /^private-[a-f0-9]{24}$/i.test(id)) return id;
                    const numberId = Number(id);
                    return Number.isSafeInteger(numberId) && numberId > 0 ? numberId : null;
                }).filter(id => id !== null))]
                : [];
            return {
                vocab: normalizeIds(parsed.vocab),
                kanji: normalizeIds(parsed.kanji),
                grammar: normalizeIds(parsed.grammar)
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

    function getLearnedIds(type) {
        const store = getLearnedStore();
        return store[type] || [];
    }

    function isLearned(type, id) {
        return getLearnedIds(type).includes(id);
    }

    function toggleLearned(type, id) {
        const store = getLearnedStore();
        if (!store[type]) store[type] = [];
        const idx = store[type].indexOf(id);
        const wasLearned = idx !== -1;
        if (wasLearned) {
            store[type].splice(idx, 1);
            showToast("Moved back to To Learn section", "info");
        } else {
            store[type].push(id);
            playSound("correct");
            showToast("Moved to Learned section! 覚え済み ✓", "success");
        }
        saveLearnedStore(store);
        applyFilters(type);
    }

    // --- Filter State & Progress Calculation ---
    const currentFilters = {
        vocab: 'unlearned',
        kanji: 'unlearned',
        grammar: 'unlearned'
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
        localStorage.setItem(LEVEL_STORAGE_KEY, currentLevel);
        renderLevelPills();
        updateLevelBanner();
        if (window.ReadingPractice) window.ReadingPractice.onLevelChange(currentLevel);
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
        const itemIdArg = typeof item.id === "string" ? `'${item.id}'` : item.id;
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
                                onclick="App.toggleLearned('vocab', ${itemIdArg})"
                                title="${isItemLearned ? 'Move back to To Learn section' : 'Mark as Learned (moves to Learned section)'}">
                            <i class="fa-solid fa-${isItemLearned ? 'rotate-left' : 'bookmark'}"></i>
                            ${isItemLearned ? 'Move Back' : 'Mark Learned'}
                        </button>
                        <button class="btn-audio-circle" onclick="App.speakAudio('${item.word.replace(/'/g, "\\'")}', this)" title="Speak word">
                            <i class="fa-solid fa-volume-high"></i>
                        </button>
                        <button class="btn-ghost-sm" onclick="App.deleteVocab(${itemIdArg})" title="Delete word">
                            <i class="fa-solid fa-trash-can"></i>
                        </button>
                        <button class="btn-ghost-sm card-expand-toggle" type="button"
                                aria-expanded="false" aria-label="Show example sentences"
                                title="Show example sentences">
                            <i class="fa-solid fa-chevron-down"></i>
                        </button>
                    </div>
                </div>
                <div class="vocab-meaning">${item.meaning}</div>
                ${item.is_private ? '<span class="private-item-badge">Private to your account</span>' : ''}

                <div class="sentences-list card-details hidden">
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
        const itemIdArg = typeof item.id === "string" ? `'${item.id}'` : item.id;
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
                        <br><small class="muted-subtext">${c.sentence_en || ''}</small>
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
                            <div class="kanji-card-actions" style="display: flex; gap: 6px; align-items: center;">
                                <button class="btn-learned-toggle ${isItemLearned ? 'learned' : ''}" 
                                        onclick="App.toggleLearned('kanji', ${itemIdArg})"
                                        title="${isItemLearned ? 'Move back to To Learn section' : 'Mark as Learned (moves to Learned section)'}">
                                    <i class="fa-solid fa-${isItemLearned ? 'rotate-left' : 'bookmark'}"></i>
                                    ${isItemLearned ? 'Move Back' : 'Mark Learned'}
                                </button>
                                <button class="btn-audio-circle" onclick="App.speakAudio('${item.character}', this)" title="Speak kanji">
                                    <i class="fa-solid fa-volume-high"></i>
                                </button>
                                <button class="btn-ghost-sm" onclick="App.deleteKanji(${itemIdArg})" title="Delete kanji">
                                    <i class="fa-solid fa-trash-can"></i>
                                </button>
                                <button class="btn-ghost-sm card-expand-toggle" type="button"
                                        aria-expanded="false" aria-label="Show compounds and sentences"
                                        title="Show compounds and sentences">
                                    <i class="fa-solid fa-chevron-down"></i>
                                </button>
                            </div>
                        </div>
                        <div class="reading-tag-row">
                            <div class="reading-pill">
                                <span class="pill-lbl on">ON</span>
                                <span>${item.onyomi || '—'}</span>
                            </div>
                            ${item.is_private ? '<span class="private-item-badge">Private to your account</span>' : ''}
                            <div class="reading-pill">
                                <span class="pill-lbl kun">KUN</span>
                                <span>${item.kunyomi || '—'}</span>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="compounds-section card-details hidden">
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
                                title="${isItemLearned ? 'Move back to To Learn section' : 'Mark as Learned (moves to Learned section)'}">
                            <i class="fa-solid fa-${isItemLearned ? 'rotate-left' : 'bookmark'}"></i>
                            ${isItemLearned ? 'Move Back' : 'Mark Learned'}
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
                    <h4 class="sentences-heading">Example Sentences:</h4>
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
                document.body.classList.toggle("favorites-mode", tab.dataset.tab === "favorites");
                if (tab.dataset.tab === "favorites") loadFavorites();
            });
        });
    }

    async function loadFavorites() {
        const grid = document.getElementById("favorites-grid");
        const empty = document.getElementById("favorites-empty");
        const message = document.getElementById("favorites-message");
        if (!grid || !empty || !message) return;
        message.textContent = "";
        try {
            const response = await fetch("/api/favorites");
            const result = await response.json();
            if (!response.ok) {
                if (response.status === 401) {
                    favoriteList = [];
                    renderFavoriteCards();
                    message.textContent = "Sign in to save and view favorite words.";
                    return;
                }
                throw new Error(result.error || "Could not load favorite words.");
            }
            favoriteList = result;
            renderFavoriteCards();
        } catch (error) {
            message.textContent = error.message || "Could not load favorite words.";
        }
    }

    function renderFavoriteCards() {
        const grid = document.getElementById("favorites-grid");
        const empty = document.getElementById("favorites-empty");
        grid.replaceChildren();
        empty.classList.toggle("hidden", favoriteList.length > 0);

        favoriteList.forEach(item => {
            const card = document.createElement("article");
            card.className = "card vocab-card favorite-word-card";

            const header = document.createElement("div");
            header.className = "card-header";
            const wordInfo = document.createElement("div");
            wordInfo.className = "vocab-main";
            const word = document.createElement("span");
            word.className = "vocab-word";
            word.textContent = item.word;
            const reading = document.createElement("span");
            reading.className = "vocab-reading";
            reading.textContent = `【${item.reading}】`;
            wordInfo.append(word, reading);

            const actions = document.createElement("div");
            actions.className = "favorite-word-actions";
            const audioButton = document.createElement("button");
            audioButton.className = "btn-audio-circle";
            audioButton.type = "button";
            audioButton.title = "Speak word";
            audioButton.innerHTML = '<i class="fa-solid fa-volume-high"></i>';
            audioButton.addEventListener("click", () => speakAudio(item.word, audioButton));
            const removeButton = document.createElement("button");
            removeButton.className = "btn-ghost-sm";
            removeButton.type = "button";
            removeButton.title = "Remove favorite";
            removeButton.innerHTML = '<i class="fa-solid fa-trash-can"></i>';
            removeButton.addEventListener("click", () => deleteFavorite(item.id));
            actions.append(audioButton, removeButton);
            header.append(wordInfo, actions);

            const meaning = document.createElement("div");
            meaning.className = "vocab-meaning";
            meaning.textContent = item.meaning;
            card.append(header, meaning);
            (item.sentences || []).forEach(sentence => {
                const example = document.createElement("div");
                example.className = "sentence-item";
                const japanese = document.createElement("span");
                japanese.className = "sentence-jp";
                japanese.textContent = sentence.japanese;
                const sentenceReading = document.createElement("span");
                sentenceReading.className = "sentence-reading";
                sentenceReading.textContent = sentence.reading || "";
                const english = document.createElement("span");
                english.className = "sentence-en";
                english.textContent = sentence.english;
                example.append(japanese, sentenceReading, english);
                card.appendChild(example);
            });
            grid.appendChild(card);
        });
    }

    async function deleteFavorite(itemId) {
        try {
            const response = await fetch(`/api/favorites/${encodeURIComponent(itemId)}`, {
                method: "DELETE"
            });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || "Could not remove favorite word.");
            favoriteList = favoriteList.filter(item => item.id !== itemId);
            renderFavoriteCards();
            showToast("Favorite word removed.", "info");
        } catch (error) {
            showToast(error.message || "Could not remove favorite word.", "error");
        }
    }

    async function addFavorite(event) {
        event.preventDefault();
        const input = document.getElementById("favorite-word-input");
        const button = document.getElementById("favorite-add-button");
        const message = document.getElementById("favorites-message");
        const word = input.value.trim();
        if (!word) return;

        button.disabled = true;
        message.textContent = "Generating vocabulary details...";
        try {
            const response = await fetch("/api/ai/add-favorite", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ word })
            });
            const result = await response.json();
            if (!response.ok) {
                if (response.status === 401 || response.status === 403) openAccountModal();
                throw new Error(result.error || "Could not add favorite word.");
            }
            input.value = "";
            favoriteList.unshift(result.item);
            renderFavoriteCards();
            message.textContent = "";
            showToast(`"${word}" added to Favorite Words.`, "success");
        } catch (error) {
            message.textContent = error.message || "Could not add favorite word.";
        } finally {
            button.disabled = false;
        }
    }

    function initFavorites() {
        const form = document.getElementById("favorite-add-form");
        if (form) form.addEventListener("submit", addFavorite);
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

    function setStudyCardExpanded(card, expanded) {
        const details = card.querySelector(".card-details");
        const button = card.querySelector(".card-expand-toggle");
        if (!details || !button) return;

        details.classList.toggle("hidden", !expanded);
        card.classList.toggle("is-expanded", expanded);
        button.setAttribute("aria-expanded", String(expanded));

        const label = expanded
            ? (card.classList.contains("vocab-card") ? "Hide example sentences" : "Hide compounds and sentences")
            : (card.classList.contains("vocab-card") ? "Show example sentences" : "Show compounds and sentences");
        button.setAttribute("aria-label", label);
        button.title = label;
        button.innerHTML = `<i class="fa-solid fa-chevron-${expanded ? "up" : "down"}"></i>`;
    }

    function toggleStudyCard(card) {
        const details = card.querySelector(".card-details");
        if (!details) return;
        setStudyCardExpanded(card, details.classList.contains("hidden"));
    }

    function initStudyCardExpansion() {
        ["vocab-grid", "kanji-grid"].forEach(gridId => {
            const grid = document.getElementById(gridId);
            if (!grid) return;

            grid.addEventListener("click", event => {
                const card = event.target.closest(".vocab-card, .kanji-card");
                if (!card || !grid.contains(card)) return;

                const clickedToggle = event.target.closest(".card-expand-toggle");
                if (!clickedToggle && event.target.closest("button, a, input, select, textarea")) return;

                grid.querySelectorAll(".vocab-card.is-expanded, .kanji-card.is-expanded")
                    .forEach(openCard => {
                        if (openCard !== card) setStudyCardExpanded(openCard, false);
                    });
                toggleStudyCard(card);
            });
        });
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
        document.getElementById("ai-add-type")?.addEventListener("change", updateQuickAIAddPrompt);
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

    function openQuickAIAdd(type) {
        if (!currentAccount || (!currentAccount.is_pro && !currentAccount.is_admin)) {
            closeModals();
            openAccountModal();
            showToast("Sign in to a Pro account to add private AI study items.", "info");
            return;
        }
        const input = document.getElementById("ai-add-term");
        document.getElementById("form-ai-add").reset();
        document.getElementById("ai-add-type").value = type;
        updateQuickAIAddPrompt();
        document.getElementById("modal-ai-add").classList.remove("hidden");
        input.focus();
    }

    function updateQuickAIAddPrompt() {
        const isVocab = document.getElementById("ai-add-type").value === "vocab";
        document.getElementById("ai-add-title").innerHTML = isVocab
            ? '<i class="fa-solid fa-wand-magic-sparkles"></i> Add Vocabulary with AI'
            : '<i class="fa-solid fa-wand-magic-sparkles"></i> Add Kanji with AI';
        document.getElementById("ai-add-description").textContent =
            `Generate all details for ${currentLevel} and save them privately to your account.`;
        document.getElementById("ai-add-term-label").textContent =
            isVocab ? "Japanese vocabulary word" : "Kanji character";
        const input = document.getElementById("ai-add-term");
        input.placeholder = isVocab ? "e.g. 食べる" : "e.g. 駐";
        input.maxLength = isVocab ? 100 : 8;
    }

    async function submitAIAdd(event) {
        event.preventDefault();
        const type = document.getElementById("ai-add-type").value;
        if (type !== "vocab" && type !== "kanji") return;
        const termInput = document.getElementById("ai-add-term");
        const term = termInput.value.trim();
        if (!term) {
            showToast("Enter a Japanese word or kanji first.", "error");
            return;
        }
        const button = document.getElementById("btn-ai-add-submit");
        const originalLabel = button.innerHTML;
        button.disabled = true;
        button.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Generating and saving...';
        try {
            const response = await fetch("/api/ai/add-item", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    type,
                    level: currentLevel,
                    term
                })
            });
            const result = await response.json();
            if (!response.ok) {
                if (response.status === 401 || response.status === 403) {
                    closeModals();
                    openAccountModal();
                }
                throw new Error(result.error || "Could not generate and save the study item.");
            }
            closeModals();
            event.target.reset();
            const label = type === "vocab" ? "Vocabulary" : "Kanji";
            showToast(`${label} "${term}" generated and added privately to ${currentLevel}.`, "success");
            if (type === "vocab") await loadVocab();
            else await loadKanji();
        } catch (err) {
            showToast(err.message || "Could not generate and save the study item.", "error");
        } finally {
            button.disabled = false;
            button.innerHTML = originalLabel;
        }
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
        const vocabulary_notes = document.getElementById("speaking-vocabulary-notes").value
            .split(",").map(note => note.trim()).filter(Boolean);

        try {
            const res = await fetch("/api/speaking", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ level: currentLevel, title, target_text, furigana_text, english_translation, vocabulary_notes })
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

    async function generateStudyData(kind, button) {
        const payload = { type: kind, level: currentLevel };
        if (kind === "vocab") {
            payload.word = document.getElementById("vocab-word").value.trim();
        } else if (kind === "kanji") {
            payload.character = document.getElementById("kanji-character").value.trim();
        } else if (kind === "grammar") {
            payload.title = document.getElementById("grammar-title").value.trim();
        } else {
            payload.title = document.getElementById("speaking-title").value.trim();
            payload.target_text = document.getElementById("speaking-target-text").value.trim();
        }

        const originalLabel = button.innerHTML;
        button.disabled = true;
        button.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Generating...';
        try {
            const response = await fetch("/api/ai/generate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            const result = await response.json();
            if (!response.ok) {
                if (response.status === 401 || response.status === 403) openAccountModal();
                throw new Error(result.error || "AI generation failed.");
            }

            const generated = result.data;
            if (kind === "vocab") {
                document.getElementById("vocab-word").value = generated.word || payload.word;
                document.getElementById("vocab-reading").value = generated.reading;
                document.getElementById("vocab-meaning").value = generated.meaning;
                fillSentenceBlocks("#vocab-sentences-wrapper", [".vocab-s-jp", ".vocab-s-rd", ".vocab-s-en"],
                    generated.sentences, ["japanese", "reading", "english"]);
            } else if (kind === "kanji") {
                document.getElementById("kanji-character").value = generated.character || payload.character;
                document.getElementById("kanji-onyomi").value = generated.onyomi;
                document.getElementById("kanji-kunyomi").value = generated.kunyomi;
                document.getElementById("kanji-meaning").value = generated.meaning;
                fillSentenceBlocks("#kanji-compounds-wrapper",
                    [".k-c-word", ".k-c-reading", ".k-c-meaning", ".k-c-sent", ".k-c-sent-en"],
                    generated.compounds, ["word", "reading", "meaning", "sentence", "sentence_en"]);
            } else if (kind === "grammar") {
                document.getElementById("grammar-title").value = generated.title || payload.title;
                document.getElementById("grammar-structure").value = generated.structure;
                document.getElementById("grammar-meaning").value = generated.meaning;
                fillSentenceBlocks("#grammar-sentences-wrapper", [".g-s-jp", ".g-s-rd", ".g-s-en"],
                    generated.sentences, ["japanese", "reading", "english"]);
            } else {
                document.getElementById("speaking-title").value = generated.title || payload.title;
                document.getElementById("speaking-target-text").value = generated.target_text;
                document.getElementById("speaking-furigana-text").value = generated.target_text;
                document.getElementById("speaking-english").value = generated.english_translation;
                document.getElementById("speaking-vocabulary-notes").value = generated.vocabulary_notes.join(", ");
                showToast("Speaking paragraph refreshed. Your daily AI refresh is used.", "success");
                return;
            }
            showToast("AI study details filled. Review them before saving.", "success");
        } catch (err) {
            console.error("AI assist error:", err);
            showToast(err.message || "AI generation failed.", "error");
        } finally {
            button.disabled = false;
            button.innerHTML = originalLabel;
        }
    }

    function fillSentenceBlocks(wrapperSelector, selectors, items, keys) {
        const blocks = document.querySelectorAll(`${wrapperSelector} .sentence-input-block, ${wrapperSelector} .compound-input-block`);
        blocks.forEach((block, index) => {
            selectors.forEach((selector, fieldIndex) => {
                const field = block.querySelector(selector);
                if (field) field.value = items[index] ? items[index][keys[fieldIndex]] || "" : "";
            });
        });
    }

    async function refreshAccountState() {
        try {
            const response = await fetch("/api/auth/me");
            const result = await response.json();
            mongoConfigured = Boolean(result.mongodb_configured);
            currentAccount = result.authenticated ? result.user : null;
            renderAccountState();
        } catch (err) {
            console.error("Account status error:", err);
            currentAccount = null;
            mongoConfigured = false;
            renderAccountState();
        }
    }

    function renderAccountState() {
        const label = document.getElementById("account-button-label");
        const status = document.getElementById("account-status");
        const authForms = document.getElementById("account-auth-forms");
        const signedIn = document.getElementById("account-signed-in");
        const adminPanel = document.getElementById("admin-account-panel");
        const adminDashboardLink = document.getElementById("btn-admin-dashboard");
        if (!label || !status) return;

        if (!currentAccount) {
            label.textContent = "Sign in";
            if (adminDashboardLink) adminDashboardLink.classList.add("hidden");
            authForms.classList.remove("hidden");
            signedIn.classList.add("hidden");
            adminPanel.classList.add("hidden");
            status.textContent = mongoConfigured
                ? "Create an account or sign in. AI assistance is available to Pro accounts."
                : "Accounts and Pro AI require MongoDB. Configure MONGODB_URI on the server to enable them.";
            return;
        }

        label.textContent = currentAccount.is_admin
            ? "Admin account"
            : (currentAccount.is_pro ? "Pro account" : "Free account");
        if (adminDashboardLink) {
            adminDashboardLink.classList.toggle("hidden", !currentAccount.is_admin);
        }
        authForms.classList.add("hidden");
        signedIn.classList.remove("hidden");
        status.textContent = currentAccount.is_admin
            ? `${currentAccount.email} · Admin — all features enabled`
            : `${currentAccount.email} · ${currentAccount.is_pro ? "Pro — AI assist enabled" : "Free — AI assist is unavailable"}`;
        if (currentAccount.is_admin) {
            adminPanel.classList.remove("hidden");
            loadAdminUsers();
        } else {
            adminPanel.classList.add("hidden");
        }
    }

    function openAccountModal() {
        document.getElementById("modal-account").classList.remove("hidden");
    }

    function setAccountMode(mode) {
        const registering = mode === "register";
        document.getElementById("form-account-login").classList.toggle("hidden", registering);
        document.getElementById("form-account-register").classList.toggle("hidden", !registering);
        document.getElementById("account-login-tab").classList.toggle("active", !registering);
        document.getElementById("account-register-tab").classList.toggle("active", registering);
    }

    async function submitAccount(event, action) {
        event.preventDefault();
        const formData = new FormData(event.target);
        try {
            const response = await fetch(`/api/auth/${action === "register" ? "register" : "login"}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    email: formData.get("email"),
                    password: formData.get("password"),
                    admin_token: formData.get("admin_token")
                })
            });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || "Account request failed.");
            currentAccount = result.user;
            event.target.reset();
            renderAccountState();
            if (document.querySelector('.nav-tab[data-tab="favorites"].active')) loadFavorites();
            showToast(action === "register" ? "Account created." : "Signed in.", "success");
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    async function logoutAccount() {
        try {
            const response = await fetch("/api/auth/logout", { method: "POST" });
            if (!response.ok) throw new Error("Could not sign out.");
            window.location.assign("/");
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    async function loadAdminUsers() {
        const container = document.getElementById("admin-users-list");
        try {
            const response = await fetch("/api/admin/users");
            const users = await response.json();
            if (!response.ok) throw new Error(users.error || "Could not load accounts.");
            container.replaceChildren();
            users.forEach(user => {
                const row = document.createElement("div");
                row.className = "admin-user-row";
                const email = document.createElement("span");
                email.textContent = `${user.email} · ${user.is_admin ? "Admin" : (user.is_pro ? "Pro" : "Free")}`;
                row.appendChild(email);
                if (!user.is_admin) {
                    const button = document.createElement("button");
                    button.className = "btn btn-outline-sm";
                    button.type = "button";
                    button.textContent = user.is_pro ? "Remove Pro" : "Grant Pro";
                    button.addEventListener("click", () => updateAccountPlan(user.id, !user.is_pro));
                    row.appendChild(button);
                }
                container.appendChild(row);
            });
        } catch (err) {
            container.textContent = err.message;
        }
    }

    async function updateAccountPlan(userId, isPro) {
        try {
            const response = await fetch(`/api/admin/users/${encodeURIComponent(userId)}/plan`, {
                method: "PATCH",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ is_pro: isPro })
            });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || "Could not update account.");
            if (currentAccount && currentAccount.id === result.id) currentAccount = result;
            renderAccountState();
            showToast(`${result.email} is now ${result.is_pro ? "Pro" : "Free"}.`, "success");
        } catch (err) {
            showToast(err.message, "error");
        }
    }

    // Initialize on window load
    window.addEventListener("DOMContentLoaded", () => {
        initTheme();
        initLazyObserver();
        initNavigation();
        initFavorites();
        initSearchFilters();
        initStudyCardExpansion();
        initModals();
        loadLevels();
        loadVoices();
        refreshAccountState();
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
        openQuickAIAdd,
        updateQuickAIAddPrompt,
        submitAIAdd,
        switchModalType,
        closeModals,
        handleCreateLevel,
        handleCreateVocab,
        handleCreateKanji,
        handleCreateGrammar,
        handleCreateSpeaking,
        generateStudyData,
        openAccountModal,
        setAccountMode,
        submitAccount,
        logoutAccount,
        showToast,
        toggleLearned,
        setFilter,
        exportPDF,
        isLearned,
        getLearnedIds
    };
})();
