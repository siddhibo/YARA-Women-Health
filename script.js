document.getElementById("pcos-form").addEventListener("submit", async (e) => {
  e.preventDefault();

  const formData = new FormData(e.target);
  const city = formData.get("city") || "your area";
  formData.delete("city");

  const data = Object.fromEntries(formData.entries());
  Object.keys(data).forEach(k => data[k] = parseFloat(data[k]));

  if (Object.values(data).some(v => isNaN(v))) {
    document.getElementById("result").innerText = "❗Please fill all fields correctly.";
    document.getElementById("map-link").style.display = "none";
    return;
  }

  document.getElementById("result").innerText = "🔄 Predicting...";
  document.getElementById("map-link").style.display = "none";

  try {
    const res = await fetch("http://localhost:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    if (!res.ok) throw new Error(`Server error: ${res.status}`);

    const out = await res.json();
    const message = out.prediction === 1
      ? "🌸 PCOS is likely based on input."
      : "✅ PCOS is unlikely based on input.";

    document.getElementById("result").innerText = message;

    if (out.prediction === 1) {
      document.getElementById("map-link").style.display = "block";
      document.getElementById("map-button").onclick = () => openDoctorSearch(city);
    } else {
      document.getElementById("map-link").style.display = "none";
    }

  } catch (err) {
    document.getElementById("result").innerText =
      "⚠️ Couldn't reach prediction service. Please check if the backend is running.";
    document.getElementById("map-link").style.display = "none";
    console.error("Error during prediction:", err);
  }
});

function openDoctorSearch(city) {
  const query = `PCOS specialist in ${city}`;
  const url = `https://www.google.com/maps/search/${encodeURIComponent(query)}`;
  window.open(url, "_blank");
}
