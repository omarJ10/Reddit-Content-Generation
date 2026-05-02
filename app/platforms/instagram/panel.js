// Instagram panel — Pattern Analytics.
// Replace fetch logic with whatever your /api/instagram/... endpoints return.

const API = "/api/instagram";

const $ = (id) => document.getElementById(id);

async function generate() {
    const idea = $("igIdea").value.trim();
    const vibe = $("igVibe").value;
    const status = $("igStatus");
    const btn = $("igGenerateBtn");
    const result = $("igResultCard");

    if (!idea) {
        status.textContent = "Type your idea first.";
        return;
    }

    btn.disabled = true;
    status.textContent = "Generating…";
    try {
        const res = await fetch(`${API}/generate`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ idea, vibe }),
        });
        if (!res.ok) {
            const detail = await res.text();
            throw new Error(`HTTP ${res.status}: ${detail}`);
        }
        const data = await res.json();
        $("igCaption").textContent = data.caption || "";
        $("igHashtags").textContent = (data.hashtags || []).join(" ");
        result.hidden = false;
        status.textContent = "";
    } catch (err) {
        status.textContent = String(err.message || err);
    } finally {
        btn.disabled = false;
    }
}

async function copyAll() {
    const caption = $("igCaption").textContent;
    const tags = $("igHashtags").textContent;
    try {
        await navigator.clipboard.writeText(`${caption}\n\n${tags}`);
        $("igStatus").textContent = "Copied caption + hashtags.";
    } catch {
        $("igStatus").textContent = "Copy failed.";
    }
}

$("igGenerateBtn")?.addEventListener("click", () => { void generate(); });
$("igCopyBtn")?.addEventListener("click", () => { void copyAll(); });
