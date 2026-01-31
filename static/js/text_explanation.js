async function generateText() {
    const topic = document.getElementById("topic").value;
    const length = document.getElementById("length").value;

    const res = await fetch("/api/generate-text", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({topic, length})
    });

    const data = await res.json();
    document.getElementById("output").innerText = data.content;
}
