const PracticeStreaks = (() => {
    const weekdays = [
        { short: "M", full: "Monday" },
        { short: "T", full: "Tuesday" },
        { short: "W", full: "Wednesday" },
        { short: "Th", full: "Thursday" },
        { short: "F", full: "Friday" },
        { short: "Sa", full: "Saturday" },
        { short: "Su", full: "Sunday" }
    ];

    function getToday() {
        const now = new Date();
        const month = String(now.getMonth() + 1).padStart(2, "0");
        const day = String(now.getDate()).padStart(2, "0");
        return `${now.getFullYear()}-${month}-${day}`;
    }

    function render(activity, streak) {
        document.querySelectorAll(`.practice-streak[data-activity="${activity}"]`).forEach(container => {
            container.replaceChildren();
            container.classList.remove("streak-error");

            const summary = document.createElement("div");
            summary.className = "streak-summary";

            const title = document.createElement("span");
            title.className = "streak-title";
            title.textContent = `${activity === "reading" ? "Reading" : "Speaking"} streak`;

            const count = document.createElement("strong");
            count.className = "streak-week-count";
            count.textContent = `${streak.streak_weeks} ${streak.streak_weeks === 1 ? "week" : "weeks"} in a row`;

            const progress = document.createElement("span");
            progress.className = "streak-week-progress";
            progress.textContent = `${streak.days_completed.length} of 7 days this week`;

            summary.append(title, count, progress);

            const days = document.createElement("div");
            days.className = "streak-days";
            days.setAttribute("role", "list");
            const today = new Date(`${getToday()}T00:00:00`).getDay();
            const todayIndex = (today + 6) % 7;

            weekdays.forEach((weekday, index) => {
                const complete = streak.days_completed.includes(index);
                const day = document.createElement("div");
                day.className = `streak-day${complete ? " is-complete" : ""}${index === todayIndex ? " is-today" : ""}`;
                day.setAttribute("role", "listitem");
                day.setAttribute("aria-label", `${weekday.full}: ${complete ? "complete" : "not complete"}`);

                const label = document.createElement("span");
                label.textContent = weekday.short;
                const mark = document.createElement("span");
                mark.className = "streak-day-mark";
                mark.textContent = complete ? "✓" : "·";
                day.append(label, mark);
                days.appendChild(day);
            });

            container.append(summary, days);
        });
    }

    function showError(message) {
        document.querySelectorAll(".practice-streak").forEach(container => {
            container.textContent = message;
            container.classList.add("streak-error");
        });
    }

    async function load() {
        try {
            const response = await fetch(`/api/practice/streaks?date=${encodeURIComponent(getToday())}`);
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || "Could not load practice streaks.");
            render("reading", result.reading);
            render("speaking", result.speaking);
        } catch (error) {
            showError(error.message || "Could not load practice streaks.");
        }
    }

    async function complete(activity) {
        try {
            const response = await fetch(`/api/practice/streaks/${activity}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ date: getToday() })
            });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || "Could not save your practice streak.");
            render(activity, result.streak);
            return result.streak;
        } catch (error) {
            App.showToast(error.message || "Could not save your practice streak.", "error");
            return null;
        }
    }

    window.addEventListener("DOMContentLoaded", load);
    return { complete, getToday, load, render };
})();

window.PracticeStreaks = PracticeStreaks;
