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

    async function launch(mode) {
        currentMode = mode;
        const level = App.currentLevel;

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

            const res = await fetch(url);
            const data = await res.json();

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
                <span style="color: #065f46; font-size: 1.05rem;">
                    <i class="fa-solid fa-circle-check"></i> <strong>正解 (Correct!)</strong> +${pointsEarned} pts
                    ${streak >= 3 ? ` <span style="color: #ea580c;">🔥 ${streak}x Combo!</span>` : ''}
                </span>
                <br><small style="color: #475569;">${q.explanation || ''}</small>
            `;
        } else {
            App.playSound("wrong");
            btnElement.classList.add("wrong");
            streak = 0;

            feedbackText.innerHTML = `
                <span style="color: #991b1b; font-size: 1.05rem;">
                    <i class="fa-solid fa-circle-xmark"></i> <strong>残念 (Incorrect)</strong>
                </span>
                <br><small style="color: #475569;">${q.explanation || `Correct: ${q.correct_option}`}</small>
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
        handleSelectOption,
        nextQuestion,
        replayCurrentGame,
        exitGame,
        startQuickGame
    };
})();
