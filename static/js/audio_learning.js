async function generateAudio() {
    const topic = document.getElementById("topic").value;

    if (!topic) {
        alert("Please enter a topic");
        return;
    }

    const response = await fetch("/api/generate-audio", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic })
    });

    const data = await response.json();

    document.getElementById("scriptOutput").innerText = data.script;

    const audio = document.getElementById("audioPlayer");
    audio.src = data.audio_url;
    audio.load();
    audio.play();
}
