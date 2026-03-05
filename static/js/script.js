document.getElementById("priceForm").addEventListener("submit", function (e) {
    e.preventDefault();

    const formData = new FormData(this);
    const resultEl = document.getElementById("result");

    // Show loading text
    resultEl.innerText = "Predicting price...";

    fetch("/predict", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        // Backend already formats ₹ / Lakhs / Crores
        resultEl.innerText = "Estimated Price: " + data.price;
    })
    .catch(error => {
        resultEl.innerText = "Error predicting price. Please try again.";
        console.error(error);
    });
});
