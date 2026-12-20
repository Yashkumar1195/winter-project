// Linear prediction model.
// Weights match the relationships used in generate_dataset.py (the Python project).
// To use weights from a model you trained yourself, replace the values below.
const MODEL = {
  intercept: 5,
  weights: {
    study: 2.5,        // per hour of study
    attendance: 0.25,  // per % attendance
    sleep: 0.5,        // per hour of sleep
    previous: 0.35,    // per % in previous exam
    assignments: 0.8,  // per assignment completed
    internet: -1.2,    // per hour of internet use
    extracurricular: 2.0 // 1 if takes part, else 0
  }
};

// Input sliders and their display labels
const sliderIds = ["study", "attendance", "sleep", "previous", "assignments", "internet"];

// Keep the displayed value next to each slider up to date
sliderIds.forEach((id) => {
  const input = document.getElementById(id);
  const label = document.getElementById(id + "-val");
  const update = () => {
    label.textContent = Number(input.value).toFixed(input.step.includes(".") ? 1 : 0);
  };
  input.addEventListener("input", update);
  update();
});

// Return a score (0 to 100) from the input values
function predictScore(values) {
  const w = MODEL.weights;
  const raw =
    MODEL.intercept +
    w.study * values.study +
    w.attendance * values.attendance +
    w.sleep * values.sleep +
    w.previous * values.previous +
    w.assignments * values.assignments +
    w.internet * values.internet +
    w.extracurricular * values.extracurricular;
  return Math.min(100, Math.max(0, raw));
}

// Map a score to a performance level
function gradeLabel(score) {
  if (score >= 75) return "Excellent";
  if (score >= 60) return "Good";
  if (score >= 40) return "Average";
  return "At Risk";
}

// Give suggestions based on the inputs
function buildSuggestions(v) {
  const tips = [];
  if (v.study < 3) tips.push("Increase daily study time to at least 3 hours.");
  if (v.attendance < 75) tips.push("Improve attendance; aim for 75% or more.");
  if (v.sleep < 6) tips.push("Get at least 6 to 7 hours of sleep for better focus.");
  if (v.assignments < 12) tips.push("Complete more assignments to strengthen understanding.");
  if (v.internet > 5) tips.push("Reduce non-study internet use to free up study time.");
  return tips;
}

// Read the form values
function readInputs() {
  return {
    study: parseFloat(document.getElementById("study").value),
    attendance: parseFloat(document.getElementById("attendance").value),
    sleep: parseFloat(document.getElementById("sleep").value),
    previous: parseFloat(document.getElementById("previous").value),
    assignments: parseInt(document.getElementById("assignments").value, 10),
    internet: parseFloat(document.getElementById("internet").value),
    extracurricular: document.getElementById("extracurricular").checked ? 1 : 0
  };
}

// Show the prediction result on the page
function showResult(values) {
  const score = predictScore(values);
  const level = gradeLabel(score);
  const levelClass = "level-" + level.replace(/\s/g, "");
  const needsSupport = level === "At Risk" || level === "Average";

  const tips = buildSuggestions(values);
  const tipsHtml = tips.length
    ? "<ul class='suggestions'>" + tips.map((t) => `<li>${t}</li>`).join("") + "</ul>"
    : "";

  const message = needsSupport
    ? "<div class='message warning'>This student may need support. Suggestions:</div>"
    : "<div class='message success'>Strong outlook. Keep it up!</div>";

  document.getElementById("result").innerHTML = `
    <div class="result-score">${score.toFixed(1)}%</div>
    <div class="result-level ${levelClass}">${level}</div>
    ${message}
    ${tipsHtml}
  `;
}

// Handle form submission
document.getElementById("predict-form").addEventListener("submit", (e) => {
  e.preventDefault();
  showResult(readInputs());
});

// Factor analysis chart (Chart.js)
function drawFactorChart() {
  const w = MODEL.weights;
  const labels = [
    "Study hours",
    "Attendance",
    "Sleep hours",
    "Previous score",
    "Assignments",
    "Internet hours",
    "Extracurricular"
  ];
  const values = [w.study, w.attendance, w.sleep, w.previous, w.assignments, w.internet, w.extracurricular];
  const colors = values.map((v) => (v >= 0 ? "rgba(79, 70, 229, 0.8)" : "rgba(220, 38, 38, 0.8)"));

  const ctx = document.getElementById("factor-chart");
  new Chart(ctx, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [{
        label: "Effect on score (points per unit)",
        data: values,
        backgroundColor: colors
      }]
    },
    options: {
      indexAxis: "y",
      responsive: true,
      plugins: {
        legend: { display: false }
      }
    }
  });
}

// Draw the chart when the library has loaded
if (typeof Chart !== "undefined") {
  drawFactorChart();
} else {
  window.addEventListener("load", drawFactorChart);
}

// Show an initial result so the page is not empty
showResult(readInputs());
