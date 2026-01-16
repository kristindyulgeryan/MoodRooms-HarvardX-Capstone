document.querySelectorAll(".flash-card-container").forEach((cardContainer) => {
  cardContainer.addEventListener("click", () => {
    const card = cardContainer.querySelector(".flash-card");
    card.classList.toggle("flipped");
  });
});
