(() => {
    const rows = document.getElementById("admin-user-rows");
    const totalStat = document.getElementById("stat-total");
    const proStat = document.getElementById("stat-pro");
    const adminStat = document.getElementById("stat-admin");
    const searchInput = document.getElementById("user-search");
    const resultsCount = document.getElementById("results-count");
    const emptyState = document.getElementById("admin-empty");
    const message = document.getElementById("admin-message");
    const refreshButton = document.getElementById("refresh-users");
    let users = [];

    function showMessage(text, isError = false) {
        message.textContent = text;
        message.classList.toggle("error", isError);
        message.classList.remove("hidden");
    }

    function setLoading(isLoading) {
        refreshButton.disabled = isLoading;
        refreshButton.innerHTML = isLoading
            ? '<i class="fa-solid fa-circle-notch fa-spin"></i> Loading'
            : '<i class="fa-solid fa-rotate"></i> Refresh';
    }

    function formatDate(value) {
        const date = new Date(value);
        if (Number.isNaN(date.getTime())) return "—";
        return new Intl.DateTimeFormat(undefined, {
            year: "numeric",
            month: "short",
            day: "numeric"
        }).format(date);
    }

    function updateStats() {
        totalStat.textContent = users.length.toLocaleString();
        proStat.textContent = users.filter(user => user.is_pro).length.toLocaleString();
        adminStat.textContent = users.filter(user => user.is_admin).length.toLocaleString();
    }

    function createCell(content, className) {
        const cell = document.createElement("td");
        if (className) cell.className = className;
        cell.appendChild(content);
        return cell;
    }

    function renderUsers() {
        const query = searchInput.value.trim().toLowerCase();
        const visibleUsers = users.filter(user => user.email.toLowerCase().includes(query));
        const fragment = document.createDocumentFragment();
        rows.replaceChildren();
        resultsCount.textContent = `${visibleUsers.length} of ${users.length} accounts`;
        emptyState.classList.toggle("hidden", visibleUsers.length > 0);

        visibleUsers.forEach(user => {
            const row = document.createElement("tr");
            const emailCell = document.createElement("td");
            const emailWrap = document.createElement("div");
            emailWrap.className = `account-email${user.is_admin ? " admin-user" : ""}`;
            const avatar = document.createElement("span");
            avatar.className = "account-avatar";
            avatar.textContent = user.is_admin ? "A" : (user.email.charAt(0) || "?");
            const email = document.createElement("span");
            email.textContent = user.email;
            emailWrap.append(avatar, email);
            emailCell.appendChild(emailWrap);

            const joined = document.createElement("span");
            joined.textContent = formatDate(user.created_at);

            const access = document.createElement("span");
            access.className = `access-badge ${user.is_admin ? "admin" : (user.is_pro ? "pro" : "free")}`;
            const accessIcon = document.createElement("i");
            accessIcon.className = user.is_admin
                ? "fa-solid fa-user-shield"
                : (user.is_pro ? "fa-solid fa-sparkles" : "fa-regular fa-user");
            const accessText = document.createElement("span");
            accessText.textContent = user.is_admin ? "Admin · All features" : (user.is_pro ? "Pro" : "Free");
            access.append(accessIcon, accessText);

            row.append(emailCell, createCell(joined), createCell(access));
            const actionCell = document.createElement("td");
            if (user.is_admin) {
                actionCell.textContent = "Managed by server config";
                actionCell.className = "action-column";
            } else {
                const button = document.createElement("button");
                button.type = "button";
                button.className = `plan-button${user.is_pro ? " revoke" : ""}`;
                button.textContent = user.is_pro ? "Revoke Pro" : "Grant Pro";
                button.addEventListener("click", () => updatePlan(user, !user.is_pro, button));
                actionCell.appendChild(button);
            }
            row.appendChild(actionCell);
            fragment.appendChild(row);
        });

        if (visibleUsers.length === 0) {
            const row = document.createElement("tr");
            const cell = document.createElement("td");
            cell.colSpan = 4;
            cell.className = "table-loading";
            cell.textContent = users.length ? "No accounts match your search." : "No accounts are registered yet.";
            row.appendChild(cell);
            fragment.appendChild(row);
        }
        rows.appendChild(fragment);
    }

    async function loadUsers() {
        setLoading(true);
        message.classList.add("hidden");
        rows.innerHTML = '<tr><td class="table-loading" colspan="4"><i class="fa-solid fa-circle-notch fa-spin"></i> Loading accounts...</td></tr>';
        try {
            const response = await fetch("/api/admin/users");
            const result = await response.json();
            if (response.status === 401 || response.status === 403) {
                window.location.replace("/");
                return;
            }
            if (!response.ok) throw new Error(result.error || "Could not load accounts.");
            if (!Array.isArray(result)) throw new Error("The server returned an invalid account list.");
            users = result;
            updateStats();
            renderUsers();
        } catch (error) {
            rows.replaceChildren();
            const row = document.createElement("tr");
            const cell = document.createElement("td");
            cell.colSpan = 4;
            cell.className = "table-error";
            cell.textContent = error.message || "Could not load accounts.";
            row.appendChild(cell);
            rows.appendChild(row);
            resultsCount.textContent = "";
            showMessage(error.message || "Could not load accounts.", true);
        } finally {
            setLoading(false);
        }
    }

    async function updatePlan(user, isPro, button) {
        button.disabled = true;
        button.textContent = "Saving...";
        message.classList.add("hidden");
        try {
            const response = await fetch(`/api/admin/users/${encodeURIComponent(user.id)}/plan`, {
                method: "PATCH",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ is_pro: isPro })
            });
            const result = await response.json();
            if (response.status === 401 || response.status === 403) {
                window.location.replace("/");
                return;
            }
            if (!response.ok) throw new Error(result.error || "Could not update account access.");
            users = users.map(item => item.id === result.id ? result : item);
            updateStats();
            renderUsers();
            showMessage(`${result.email} now has ${result.is_pro ? "Pro" : "Free"} access.`);
        } catch (error) {
            button.disabled = false;
            button.textContent = user.is_pro ? "Revoke Pro" : "Grant Pro";
            showMessage(error.message || "Could not update account access.", true);
        }
    }

    searchInput.addEventListener("input", renderUsers);
    refreshButton.addEventListener("click", loadUsers);
    document.getElementById("admin-logout").addEventListener("click", async event => {
        const button = event.currentTarget;
        button.disabled = true;
        try {
            const response = await fetch("/api/auth/logout", { method: "POST" });
            if (!response.ok) throw new Error("Could not sign out.");
            window.location.assign("/");
        } catch (error) {
            button.disabled = false;
            showMessage(error.message || "Could not sign out.", true);
        }
    });

    loadUsers();
})();
