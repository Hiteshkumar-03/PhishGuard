
document.getElementById("scanForm").addEventListener("submit", function(event) {
    event.preventDefault();

    const url = document.getElementById("urlInput").value.trim();
    const message = document.getElementById("message");

    try {
        const parsedURL = new URL(url);

        if (!["http:", "https:"].includes(parsedURL.protocol)) {
            throw new Error("Invalid protocol");
        }

        const hostname = parsedURL.hostname.toLowerCase();
        let score = 0;
        let reasons = [];

        if (parsedURL.protocol !== "https:") {
            score++;
            reasons.push("Website does not use HTTPS.");
        }

        if (hostname.includes("@")) {
            score++;
            reasons.push("URL contains an unusual @ symbol.");
        }

        if (hostname.split(".").length > 3) {
            score++;
            reasons.push("URL contains multiple subdomains.");
        }

        if (parsedURL.href.length > 100) {
            score++;
            reasons.push("URL is unusually long.");
        }

        const suspiciousWords = [
            "login", "verify", "update", "secure",
            "account", "password", "bank"
        ];

        if (suspiciousWords.some(word => parsedURL.href.toLowerCase().includes(word))) {
            score++;
            reasons.push("URL contains potentially suspicious keywords.");
        }

        let result = "Safe";

        if (score >= 3) {
            result = "Phishing";
        } else if (score >= 1) {
            result = "Suspicious";
        }

        const scan = {
            url: url,
            result: result,
            reasons: reasons,
            date: new Date().toLocaleString()
        };

        localStorage.setItem("latestScan", JSON.stringify(scan));

        const history = JSON.parse(localStorage.getItem("scanHistory") || "[]");
        history.unshift(scan);
        localStorage.setItem("scanHistory", JSON.stringify(history));

        window.location.href = "result.html";

    } catch (error) {
        message.textContent = "Please enter a valid HTTP or HTTPS URL.";
    }
});
