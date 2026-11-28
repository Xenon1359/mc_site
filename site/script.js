document.getElementById("btn").addEventListener("click", async () => {
  const res = await fetch("/api/visit", { method: "POST" });
  const data = await res.json();
  document.getElementById("greeting").textContent =
    `Hello! You are visitor #${data.visitor}`;
});
