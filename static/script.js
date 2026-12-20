let scanType = "url";

const input = document.getElementById("scanInput");
const tabs = document.querySelectorAll(".tab");
const resultBox = document.getElementById("result");

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    scanType = tab.dataset.type;
    tabs.forEach((item) => item.classList.toggle("active", item === tab));

    document.getElementById("inputLabel").textContent =
      scanType === "url" ? "Website URL" : "Email or message text";
    document.getElementById("inputHint").textContent =
      scanType === "url"
        ? "Enter one URL to review its visible structure."
        : "Paste message text. Remove private information first.";
    input.placeholder =
      scanType === "url"
        ? "Paste a URL, for example: https://example.com"
        : "Paste a sample message here...";
    resultBox.classList.add("hidden");
  });
});

input.addEventListener("input", () => {
  document.getElementById("charCount").textContent =
    `${input.value.length} / 5000`;
});

document.getElementById("scanButton").addEventListener("click", async () => {
  const value = input.value.trim();
  const button = document.getElementById("scanButton");

  if (!value) {
    alert("Please enter something to scan.");
    return;
  }

  button.disabled = true;
  button.querySelector("span").textContent = "Analysing...";
  resultBox.classList.add("hidden");

  try {
    const response = await fetch("/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ value, type: scanType })
    });

    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Scan failed");

    document.getElementById("resultStatus").textContent = data.status;
    document.getElementById("resultScore").textContent = data.score;
    document.getElementById("meterFill").style.width = `${data.score}%`;

    const list = document.getElementById("indicatorList");
    list.replaceChildren();
    data.indicators.forEach((indicator) => {
      const item = document.createElement("li");
      item.textContent = indicator;
      list.appendChild(item);
    });

    document.getElementById("resultNote").textContent = data.note;
    resultBox.classList.remove("hidden");
  } catch (error) {
    alert(error.message || "Could not connect to PhishShield.");
  } finally {
    button.disabled = false;
    button.querySelector("span").textContent = "Run security check";
  }
});
