async function generateImages() {
    const topic = document.getElementById("topic").value;

    const res = await fetch("/api/generate-image", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({topic})
    });

    const data = await res.json();
    document.getElementById("imageOutput").innerText = data.prompts;
}
