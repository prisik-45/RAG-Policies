const chat = document.getElementById("chat");

let pdfUploaded = false;

/* Add message to chat */
function addMessage(content, role) {
    const msg = document.createElement("div");
    msg.classList.add("message", role);
    msg.innerText = content;
    chat.appendChild(msg);
    chat.scrollTop = chat.scrollHeight;
    return msg;
}

/* Send message */
async function sendMessage() {
    const input = document.getElementById("inputBox");
    const question = input.value.trim();

    if (!question) return;

    // Block chat if PDF not uploaded
    if (!pdfUploaded) {
        addMessage(
            "Please upload an HR policy document first so I can assist you.",
            "bot"
        );
        return;
    }

    // Show user message
    addMessage(question, "user");
    input.value = "";

    // Show typing indicator
    const botMessage = addMessage("Thinking...", "bot");
    botMessage.classList.add("typing");

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question })
        });

        // Handle backend error (like no vectors)
        if (!response.ok) {
            botMessage.innerText =
                "Something went wrong. Please try again.";
            botMessage.classList.remove("typing");
            return;
        }

        // Streaming response
        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        botMessage.innerText = "";
        botMessage.classList.remove("typing");

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;

            botMessage.innerText += decoder.decode(value);
            chat.scrollTop = chat.scrollHeight;
        }

    } catch (error) {
        botMessage.innerText =
            "I'm having trouble connecting right now. Please try again.";
        botMessage.classList.remove("typing");
    }
}

/* Upload PDF */
async function uploadPDF() {
    const fileInput = document.getElementById("pdfFile");
    const status = document.getElementById("uploadStatus");

    if (!fileInput.files.length) {
        status.innerText = "Please select a PDF file first.";
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    status.innerText = "Uploading...";

    try {
        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            pdfUploaded = true;
            status.innerText = "Uploaded ✔";
            addMessage(
                "Great! I've successfully loaded your HR policy document. You can now ask me anything about it.",
                "bot"
            );
        } else {
            status.innerText = "Upload failed.";
        }

    } catch (error) {
        status.innerText = "Upload failed.";
    }
}
