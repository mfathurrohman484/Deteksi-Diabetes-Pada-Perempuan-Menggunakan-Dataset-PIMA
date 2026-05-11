async function predict() {
    const data = {
        pregnancies: document.getElementById("pregnancies").value,
        glucose: document.getElementById("glucose").value,
        bloodpressure: document.getElementById("bloodpressure").value,
        skinthickness: document.getElementById("skinthickness").value,
        insulin: document.getElementById("insulin").value,
        bmi: document.getElementById("bmi").value,
        dpf: document.getElementById("dpf").value,
        age: document.getElementById("age").value
    };

    // validasi
    for (let key in data) {
        if (data[key] === "") {
            alert("Mohon isi semua data terlebih dahulu.");
            return;
        }
    }

    const response = await fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    const circle = document.getElementById("circle");
    const percent = document.getElementById("percent");
    const status = document.getElementById("status");
    const recommendation = document.getElementById("recommendation");

    // update UI
    percent.innerText = result.probability + "%";
    status.innerText = result.status;

    circle.className = "circle " + result.level;

    recommendation.innerHTML = "";

    result.recommendation.forEach(item => {
        recommendation.innerHTML += `<li>${item}</li>`;
    });
}