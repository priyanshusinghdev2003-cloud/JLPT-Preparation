(() => {
    const message = document.getElementById("auth-message");
    const forms = document.querySelectorAll("[data-auth-form]");
    const tabs = document.querySelectorAll(".auth-tab");
    const labels = {
        login: "Sign in",
        register: "Create account"
    };

    function setAuthMode(mode, shouldScroll) {
        const selectedMode = mode === "register" ? "register" : "login";
        forms.forEach(form => {
            form.classList.toggle("hidden", form.dataset.authForm !== selectedMode);
        });
        tabs.forEach(tab => {
            const isSelected = tab.dataset.authMode === selectedMode;
            tab.classList.toggle("active", isSelected);
            tab.setAttribute("aria-selected", String(isSelected));
        });
        if (message) {
            message.textContent = "";
            message.classList.remove("error");
        }
        if (shouldScroll) {
            document.getElementById("join").scrollIntoView({ behavior: "smooth", block: "center" });
        }
    }

    document.querySelectorAll("[data-auth-mode]").forEach(control => {
        control.addEventListener("click", event => {
            if (control.matches("a")) event.preventDefault();
            setAuthMode(control.dataset.authMode, !control.classList.contains("auth-tab"));
        });
    });

    forms.forEach(form => {
        form.addEventListener("submit", async event => {
            event.preventDefault();
            const mode = form.dataset.authForm;
            const submitButton = form.querySelector('button[type="submit"]');
            const originalText = submitButton.textContent.trim();
            const formData = new FormData(form);
            submitButton.disabled = true;
            submitButton.textContent = mode === "register" ? "Creating account..." : "Signing in...";
            if (message) {
                message.textContent = "";
                message.classList.remove("error");
            }

            try {
                const response = await fetch(`/api/auth/${mode === "register" ? "register" : "login"}`, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({
                        email: formData.get("email"),
                        password: formData.get("password"),
                        admin_token: formData.get("admin_token") || ""
                    })
                });
                const result = await response.json();
                if (!response.ok) throw new Error(result.error || "Could not complete your account request.");
                window.location.assign("/");
            } catch (error) {
                if (message) {
                    message.textContent = error.message || "Could not connect. Please try again.";
                    message.classList.add("error");
                }
                submitButton.disabled = false;
                submitButton.textContent = originalText || labels[mode];
            }
        });
    });
})();
