// Safely escape text to prevent XSS when inserting into innerHTML
function escapeHTML(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

async function sendMessage() {

    const input = document.getElementById("message");
    const chatBox = document.getElementById("chat-box");
    const text = input.value.trim();

    if (!text) return;

    // Escape user input before injecting into innerHTML
    chatBox.innerHTML += `<div class="user">${escapeHTML(text)}</div>`;
    input.value = "";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: text })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        chatBox.innerHTML += `<div class="bot">${escapeHTML(data.response)}</div>`;

    } catch (err) {
        chatBox.innerHTML += `<div class="bot">⚠️ Error: ${escapeHTML(err.message)}</div>`;
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}

document
    .getElementById("pdf-upload")
    .addEventListener("change", uploadPDF);

async function uploadPDF() {

    const files = document.getElementById("pdf-upload").files;
    const pdfList = document.getElementById("pdf-list");

    for (let file of files) {

        let formData = new FormData();
        formData.append("pdf", file);

        try {
            const response = await fetch("/upload", {
                method: "POST",
                body: formData
            });

            if (!response.ok) {
                throw new Error(`Upload failed: ${response.status}`);
            }

            const data = await response.json();

            if (data.success) {
                pdfList.innerHTML += `<div class="pdf-item">${escapeHTML(file.name)}</div>`;
            } else {
                const reason = data.error || "Unknown error during indexing.";
                pdfList.innerHTML += `<div class="pdf-item" style="color:salmon;">⚠️ ${escapeHTML(file.name)}: ${escapeHTML(reason)}</div>`;
            }

        } catch (err) {
            pdfList.innerHTML += `<div class="pdf-item" style="color:salmon;">⚠️ ${escapeHTML(file.name)}: ${escapeHTML(err.message)}</div>`;
        }
    }
}