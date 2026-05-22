async function predictPrice() {

    const bedrooms = document.getElementById("bedrooms").value;
    const bathrooms = document.getElementById("bathrooms").value;
    const sqft = document.getElementById("sqft").value;
    const floors = document.getElementById("floors").value;
    const waterfront = document.getElementById("waterfront").value;
    const condition = document.getElementById("condition").value;

    const response = await fetch("http://127.0.0.1:8000/predict", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            bedrooms: Number(bedrooms),
            bathrooms: Number(bathrooms),
            sqft_living: Number(sqft),
            floors: Number(floors),
            waterfront: Number(waterfront),
            condition: Number(condition)
        })
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        "Predicted Price: $" +
        Number(data.predicted_price).toLocaleString();
}