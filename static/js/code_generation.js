async function generateCode() {
    const topic = document.getElementById("topic").value;

    if (!topic) {
        alert("Please enter an algorithm name");
        return;
    }

    const response = await fetch("/api/generate-code", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic })
    });

    const data = await response.json();

    document.getElementById("codeOutput").innerText = data.code;

    if (data.dependencies && data.dependencies.length > 0) {
        document.getElementById("depsOutput").innerText =
            "Dependencies: " + data.dependencies.join(", ");
    } else {
        document.getElementById("depsOutput").innerText = "";
    }
}
