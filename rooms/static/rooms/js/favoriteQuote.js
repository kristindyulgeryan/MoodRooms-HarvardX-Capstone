document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".favorite-quote").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();

      fetch(btn.dataset.url, {
        method: "POST",
        headers: {
          "X-CSRFToken": btn.dataset.csrf,
          "Content-Type": "application/x-www-form-urlencoded",
        },
        body: new URLSearchParams({
          quote_text: btn.dataset.quote,
          mood_id: btn.dataset.mood,
        }),
      })
        .then((res) => res.json())
        .then((data) => {
          btn.classList.toggle("saved", data.saved);
        });
    });
  });
});
