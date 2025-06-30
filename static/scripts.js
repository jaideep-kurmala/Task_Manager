document.addEventListener("DOMContentLoaded", () => {
  // 🌙 Dark Mode Toggle Logic
  const toggleBtn = document.getElementById("theme-toggle");

  // Load saved theme from localStorage
  if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark");
  }

  // Handle toggle button click
  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      document.body.classList.toggle("dark");
      const theme = document.body.classList.contains("dark") ? "dark" : "light";
      localStorage.setItem("theme", theme);
    });
  }

  // ✅ Task Completion Highlight Logic
  const tasks = document.querySelectorAll("li");

  tasks.forEach(task => {
    if (task.textContent.includes("✅")) {
      task.style.backgroundColor = "#e6ffe6";
    }
  });

  // 🧠 Future: Add filters/sorting here
});


