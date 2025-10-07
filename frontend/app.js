const ws = new WebSocket("ws://127.0.0.1:8000/ws");

const messagesDiv = document.getElementById("messages");
const inputText = document.getElementById("inputText");

// Chart.js setup
const ctx = document.getElementById("chart").getContext("2d");
const chart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: [],
        datasets: [{
            label: 'Compound Sentiment Score',
            data: [],
            borderColor: 'rgba(75, 192, 192, 1)',
            tension: 0.3,
            fill: false
        }]
    },
    options: {
        responsive: true,
        animation: false,
        scales: {
            x: { display: false },
            y: { min: -1, max: 1 }
        }
    }
});

// WebSocket events
ws.onopen = () => console.log("✅ WebSocket connected");
ws.onclose = () => console.log("❌ WebSocket disconnected");

ws.onmessage = (event) => {
    const payload = JSON.parse(event.data);
    const text = payload.text;
    const compound = payload.sentiment.compound.toFixed(3);
    const timestamp = new Date().toLocaleTimeString();

    // Add message to top
    const div = document.createElement("div");
    div.textContent = `${timestamp} | ${compound} | ${text}`;
    messagesDiv.prepend(div);

    // Update chart
    chart.data.labels.push(timestamp);
    chart.data.datasets[0].data.push(compound);
    if (chart.data.labels.length > 50) {
        chart.data.labels.shift();
        chart.data.datasets[0].data.shift();
    }
    chart.update();
};

// Debounce function
let debounceTimeout;
inputText.addEventListener("input", () => {
    clearTimeout(debounceTimeout);
    debounceTimeout = setTimeout(() => {
        sendText(inputText.value);
    }, 400); // 400ms debounce
});

// Send text via WebSocket
function sendText(text) {
    const trimmed = text.trim();
    if (!trimmed || ws.readyState !== WebSocket.OPEN) return;
    ws.send(trimmed);
}
