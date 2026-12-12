/**
 * 日本語道場 (Nihongo Dojo) - Interactive Quizzes & Games Engine
 * Modes: Vocab (Word -> Meaning), Vocab (Meaning -> Word), Kanji Challenge, Grammar Challenge
 */

const Games = (() => {
    let currentQuiz = [];
    let currentIndex = 0;
    let score = 0;
    let streak = 0;
    let maxStreak = 0;
    let correctCount = 0;
    let currentMode = "vocab_w2m";
    let isAnswered = false;
    let quizPool = "unlearned"; // 'unlearned' (default), 'learned', 'all'

    function setPool(pool) {
        quizPool = pool;
        document.querySelectorAll("#quiz-pool-selector .filter-pill").forEach(btn => btn.classList.remove("active"));
        document.getElementById(`quiz-pool-${pool}`)?.classList.add("active");
    }

    async function launch(mode) {
        currentMode = mode;
        const level = App.currentLevel;
        const itemType = mode.startsWith("vocab") ? "vocab" : mode;
        const learnedIds = App.getLearnedIds(itemType);

        if (quizPool === "learned" && learnedIds.length === 0) {
            App.showToast(`No learned ${itemType} items yet! Mark some as Learned first.`, "info");
            return;
        }

        try {
            let url = "";
            if (mode === "vocab_w2m") {
                url = `/api/quiz/vocab?level=${level}&mode=word_to_meaning&count=10`;
            } else if (mode === "vocab_m2w") {
                url = `/api/quiz/vocab?level=${level}&mode=meaning_to_word&count=10`;
            } else if (mode === "kanji") {
                url = `/api/quiz/kanji?level=${level}&count=10`;
            } else if (mode === "grammar") {
                url = `/api/quiz/grammar?level=${level}&count=10`;
            }

            if (quizPool === "learned") {
                url += `&include_ids=${learnedIds.join(",")}`;
            } else if (quizPool === "unlearned" && learnedIds.length > 0) {
                url += `&exclude_ids=${learnedIds.join(",")}`;
            }

            let res = await fetch(url);
            let data = await res.json();
            if (!res.ok) {
                throw new Error(data.error || "Failed to load quiz");
            }
            if (!Array.isArray(data)) {
                throw new Error("The quiz response was invalid.");
            }

            if ((!data || data.length === 0) && quizPool === "learned") {
                App.showToast(`No learned ${itemType} items found in level ${level}.`, "info");
                return;
            }
            if ((!data || data.length === 0) && quizPool === "unlearned" && learnedIds.length > 0) {
                App.showToast(`All ${itemType} items in ${level} are marked Learned! Switch to "Learned Section" or "All Items" to review.`, "info");
                return;
            }
            if (!data || data.length === 0) {
                App.showToast(`Not enough items in level ${level} to generate a quiz yet. Add more items!`, "error");
                return;
            }

            currentQuiz = data;
            currentIndex = 0;
            score = 0;
            streak = 0;
            maxStreak = 0;
            correctCount = 0;

            // Switch views
            document.getElementById("game-selection-panel").classList.add("hidden");
            document.getElementById("game-results-screen").classList.add("hidden");
            document.getElementById("active-game-arena").classList.remove("hidden");

            updateStats();
            renderQuestion();
        } catch (err) {
            console.error("Quiz load error:", err);
            App.showToast("Failed to load quiz", "error");
        }
    }

    function renderQuestion() {
        if (currentIndex >= currentQuiz.length) {
            finishGame();
            return;
        }

        isAnswered = false;
        const q = currentQuiz[currentIndex];

        // Update progress
        const total = currentQuiz.length;
        document.getElementById("game-progress").textContent = `${currentIndex + 1} / ${total}`;
        const pct = ((currentIndex + 1) / total) * 100;
        document.getElementById("game-progress-bar").style.width = `${pct}%`;

        // Update question elements
        document.getElementById("q-subprompt").textContent = q.sub_prompt || "Choose the correct answer:";
        document.getElementById("q-prompt").textContent = q.prompt;

        const audioBtn = document.getElementById("q-audio-btn");
        audioBtn.onclick = () => {
            if (q.audio_text) {
                App.speakAudio(q.audio_text, audioBtn);
            }
        };

        // Auto-speak Japanese prompt softly for immersion
        if (q.audio_text) {
            App.speakJapanese(q.audio_text);
        }

        // Render 4 options
        const optionsContainer = document.getElementById("q-options");
        optionsContainer.innerHTML = q.options.map((opt, idx) => {
            const letter = String.fromCharCode(65 + idx); // A, B, C, D
            return `
                <button class="option-btn" onclick="Games.handleSelectOption(${idx}, this)" data-option="${opt.replace(/"/g, '&quot;')}">
                    <span class="option-letter">${letter}</span>
                    <span class="option-text">${opt}</span>
                </button>
            `;
        }).join("");

        // Reset feedback bar
        const feedback = document.getElementById("q-feedback");
        feedback.classList.add("hidden");
    }

    function handleSelectOption(selectedIndex, btnElement) {
        if (isAnswered) return;
        isAnswered = true;

        const q = currentQuiz[currentIndex];
        const selectedValue = q.options[selectedIndex];
        const isCorrect = selectedValue === q.correct_option;

        const allButtons = document.querySelectorAll("#q-options .option-btn");
        allButtons.forEach(btn => {
            btn.disabled = true;
            if (btn.dataset.option === q.correct_option) {
                btn.classList.add("correct");
            }
        });

        const feedbackBar = document.getElementById("q-feedback");
        const feedbackText = document.getElementById("q-feedback-text");
        feedbackBar.classList.remove("hidden");

        if (isCorrect) {
            App.playSound("correct");
            btnElement.classList.add("correct");
            streak++;
            if (streak > maxStreak) maxStreak = streak;
            const pointsEarned = 100 + (streak > 1 ? (streak - 1) * 20 : 0);
            score += pointsEarned;
            correctCount++;

            feedbackText.innerHTML = `
                <span class="feedback-correct-msg">
                    <i class="fa-solid fa-circle-check"></i> <strong>正解 (Correct!)</strong> +${pointsEarned} pts
                    ${streak >= 3 ? ` <span class="feedback-combo">🔥 ${streak}x Combo!</span>` : ''}
                </span>
                <br><small class="feedback-explain-msg">${q.explanation || ''}</small>
            `;
        } else {
            App.playSound("wrong");
            btnElement.classList.add("wrong");
            streak = 0;

            feedbackText.innerHTML = `
                <span class="feedback-wrong-msg">
                    <i class="fa-solid fa-circle-xmark"></i> <strong>残念 (Incorrect)</strong>
                </span>
                <br><small class="feedback-explain-msg">${q.explanation || `Correct: ${q.correct_option}`}</small>
            `;
        }

        updateStats();

        // Listen for Enter key to advance smoothly
        const keyHandler = (e) => {
            if (e.key === "Enter" || e.key === " ") {
                e.preventDefault();
                window.removeEventListener("keydown", keyHandler);
                nextQuestion();
            }
        };
        window.addEventListener("keydown", keyHandler, { once: true });
    }

    function nextQuestion() {
        currentIndex++;
        renderQuestion();
    }

    function updateStats() {
        document.getElementById("game-score").textContent = score;
        document.getElementById("game-streak").textContent = streak;
    }

    function finishGame() {
        App.playSound("win");
        document.getElementById("active-game-arena").classList.add("hidden");
        const resultsScreen = document.getElementById("game-results-screen");
        resultsScreen.classList.remove("hidden");

        const total = currentQuiz.length;
        const percentage = Math.round((correctCount / total) * 100);

        document.getElementById("results-percentage").textContent = `${percentage}%`;
        document.getElementById("results-correct").textContent = correctCount;
        document.getElementById("results-total").textContent = total;
        document.getElementById("results-max-streak").textContent = maxStreak;
        document.getElementById("results-points").textContent = score.toLocaleString();

        const headline = document.getElementById("results-headline");
        const subtitle = document.getElementById("results-subtitle");

        if (percentage >= 90) {
            headline.textContent = "🏆 素晴らしい! (Outstanding Mastery!)";
            subtitle.textContent = "You practically aced this challenge session!";
        } else if (percentage >= 70) {
            headline.textContent = "🎉 よくできました! (Great Job!)";
            subtitle.textContent = "Strong command of this level's materials!";
        } else {
            headline.textContent = "💪 がんばりました! (Keep Practicing!)";
            subtitle.textContent = "Review the vocabulary and kanji cards and try again!";
        }
    }

    function replayCurrentGame() {
        launch(currentMode);
    }

    function exitGame() {
        document.getElementById("active-game-arena").classList.add("hidden");
        document.getElementById("game-results-screen").classList.add("hidden");
        document.getElementById("game-selection-panel").classList.remove("hidden");
    }

    function startQuickGame(mode) {
        // Switch to games tab
        const gamesTab = document.querySelector('.nav-tab[data-tab="games"]');
        if (gamesTab) {
            gamesTab.click();
        }
        setTimeout(() => {
            launch(mode);
        }, 100);
    }

    return {
        launch,
        setPool,
        handleSelectOption,
        nextQuestion,
        replayCurrentGame,
        exitGame,
        startQuickGame
    };
})();
