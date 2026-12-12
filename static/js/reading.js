const ReadingPractice = (() => {
    let assessment = null;
    let countdownId = null;
    let deadline = 0;
    let submitting = false;

    function setMessage(message, isError = false) {
        const element = document.getElementById("reading-message");
        element.textContent = message;
        element.classList.toggle("is-error", isError);
    }

    function updateLevel(level) {
        const label = document.getElementById("reading-current-level");
        if (label) label.textContent = level;
    }

    function clearAttempt() {
        clearInterval(countdownId);
        countdownId = null;
        deadline = 0;
        submitting = false;
        assessment = null;
        document.getElementById("reading-ready-card").classList.add("hidden");
        document.getElementById("reading-test-card").classList.add("hidden");
        document.getElementById("reading-results").classList.add("hidden");
        document.getElementById("reading-questions").replaceChildren();
        document.getElementById("reading-review").replaceChildren();
        document.getElementById("reading-results-passage-title").textContent = "";
        document.getElementById("reading-results-passage").textContent = "";
        document.getElementById("btn-generate-reading").disabled = false;
        document.getElementById("btn-start-reading").disabled = false;
        document.getElementById("btn-submit-reading").disabled = false;
        setMessage("");
    }

    function handleAuthError(response, result) {
        if ((response.status === 401 || response.status === 403)) {
            App.openAccountModal();
        }
        return new Error(result.error || "Could not complete the reading test.");
    }

    async function generate() {
        clearAttempt();
        const button = document.getElementById("btn-generate-reading");
        const originalLabel = button.innerHTML;
        button.disabled = true;
        button.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Creating test...';
        setMessage("Creating a level-matched passage and questions...");

        try {
            const response = await fetch("/api/reading/generate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ level: App.currentLevel })
            });
            const result = await response.json();
            if (!response.ok) throw handleAuthError(response, result);

            assessment = result;
            updateLevel(result.level);
            document.getElementById("reading-level-label").textContent = `JLPT ${result.level}`;
            document.getElementById("reading-ready-details").textContent =
                `8 questions · 4 choices each · ${Math.round(result.timer_seconds / 60)} minutes`;
            document.getElementById("reading-ready-card").classList.remove("hidden");
            document.getElementById("reading-results").classList.add("hidden");
            setMessage("Your test is ready. Start when you are ready to begin the timer.");
        } catch (error) {
            button.disabled = false;
            setMessage(error.message || "Could not create the reading test.", true);
        } finally {
            button.innerHTML = originalLabel;
        }
    }

    async function start() {
        if (!assessment || submitting) return;
        const button = document.getElementById("btn-start-reading");
        button.disabled = true;
        setMessage("Starting your timed test...");

        try {
            const response = await fetch("/api/reading/start", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ quiz_id: assessment.quiz_id })
            });
            const result = await response.json();
            if (!response.ok) throw handleAuthError(response, result);

            document.getElementById("reading-ready-card").classList.add("hidden");
            document.getElementById("reading-results").classList.add("hidden");
            document.getElementById("reading-test-card").classList.remove("hidden");
            document.getElementById("reading-test-level").textContent = `JLPT ${assessment.level}`;
            document.getElementById("reading-passage-title").textContent = assessment.title;
            document.getElementById("reading-passage").textContent = assessment.passage;
            renderQuestions(assessment.questions);
            deadline = Date.parse(result.started_at) + result.timer_seconds * 1000;
            updateTimer();
            countdownId = window.setInterval(updateTimer, 250);
            setMessage("");
        } catch (error) {
            button.disabled = false;
            setMessage(error.message || "Could not start the reading test.", true);
        }
    }

    function renderQuestions(questions) {
        const container = document.getElementById("reading-questions");
        container.replaceChildren();
        questions.forEach((question, questionIndex) => {
            const card = document.createElement("fieldset");
            card.className = "reading-question";

            const legend = document.createElement("legend");
            legend.textContent = `${questionIndex + 1}. ${question.question}`;
            card.appendChild(legend);

            const options = document.createElement("div");
            options.className = "reading-options";
            question.options.forEach((option, optionIndex) => {
                const label = document.createElement("label");
                label.className = "reading-option";

                const input = document.createElement("input");
                input.type = "radio";
                input.name = `reading-answer-${questionIndex}`;
                input.value = String(optionIndex);
                input.addEventListener("change", () => {
                    options.querySelectorAll(".reading-option").forEach(choice => {
                        choice.classList.toggle("is-selected", choice === label);
                    });
                });

                const text = document.createElement("span");
                text.textContent = option;
                label.append(input, text);
                options.appendChild(label);
            });
            card.appendChild(options);
            container.appendChild(card);
        });
    }

    function updateTimer() {
        const seconds = Math.max(0, Math.ceil((deadline - Date.now()) / 1000));
        const minutes = Math.floor(seconds / 60);
        const remainder = seconds % 60;
        document.getElementById("reading-timer").textContent =
            `${String(minutes).padStart(2, "0")}:${String(remainder).padStart(2, "0")}`;
        if (seconds === 0) submit(true);
    }

    function collectAnswers() {
        return Array.from(document.querySelectorAll(".reading-question")).map((question, index) => {
            const selected = question.querySelector(`input[name="reading-answer-${index}"]:checked`);
            return selected ? Number(selected.value) : null;
        });
    }

    async function submit(timedOut = false) {
        if (!assessment || submitting) return;
        submitting = true;
        clearInterval(countdownId);
        countdownId = null;
        const submitButton = document.getElementById("btn-submit-reading");
        submitButton.disabled = true;
        document.querySelectorAll(".reading-question input").forEach(input => {
            input.disabled = true;
        });
        if (timedOut) setMessage("Time is up. Checking your answers...");
        else setMessage("Checking your answers...");

        try {
            const response = await fetch("/api/reading/submit", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    quiz_id: assessment.quiz_id,
                    answers: collectAnswers(),
                    date: PracticeStreaks.getToday()
                })
            });
            const result = await response.json();
            if (!response.ok) throw handleAuthError(response, result);
            showResults(result);
        } catch (error) {
            submitting = false;
            submitButton.disabled = false;
            setMessage(error.message || "Could not submit the reading test.", true);
        }
    }

    function showResults(result) {
        clearInterval(countdownId);
        document.getElementById("reading-test-card").classList.add("hidden");
        document.getElementById("reading-results").classList.remove("hidden");
        document.getElementById("reading-result-status").textContent =
            result.timed_out ? "Time is up" : "Test complete";
        document.getElementById("reading-result-title").textContent =
            result.passed ? "Well done — you passed" : "Keep practicing";
        document.getElementById("reading-result-score").textContent =
            `Score: ${result.score} / ${result.total}${result.passed ? " · Pass" : " · Not passed"}`;
        document.getElementById("reading-result-streak").textContent =
            `Reading streak: ${result.streak.streak_weeks} complete ${result.streak.streak_weeks === 1 ? "week" : "weeks"} in a row.`;
        document.getElementById("reading-results-passage-title").textContent = assessment.title;
        document.getElementById("reading-results-passage").textContent = assessment.passage;
        PracticeStreaks.render("reading", result.streak);
        renderReview(result.review);
        assessment = null;
        submitting = false;
        document.getElementById("btn-generate-reading").disabled = false;
        setMessage("");
    }

    function renderReview(review) {
        const container = document.getElementById("reading-review");
        container.replaceChildren();
        review.forEach((item, index) => {
            const card = document.createElement("article");
            card.className = `reading-review-item${item.correct ? " is-correct" : " is-incorrect"}`;

            const question = document.createElement("h4");
            question.textContent = `${index + 1}. ${item.question}`;
            card.appendChild(question);

            const answer = document.createElement("p");
            answer.textContent = item.selected_index === null
                ? "No answer selected."
                : `Your answer: ${item.options[item.selected_index]}`;
            card.appendChild(answer);

            if (!item.correct) {
                const correctAnswer = document.createElement("p");
                correctAnswer.textContent = `Correct answer: ${item.options[item.correct_index]}`;
                card.appendChild(correctAnswer);
            }

            const explanation = document.createElement("p");
            explanation.textContent = item.explanation;
            card.appendChild(explanation);
            container.appendChild(card);
        });
    }

    function onLevelChange(level) {
        if (!document.getElementById("reading-results").classList.contains("hidden")) {
            updateLevel(level);
            return;
        }
        clearAttempt();
        updateLevel(level);
    }

    window.addEventListener("DOMContentLoaded", () => updateLevel(App.currentLevel));
    return { generate, onLevelChange, start, submit };
})();

window.ReadingPractice = ReadingPractice;
