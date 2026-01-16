function shuffleArray(array) {
  for (let i = array.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [array[i], array[j]] = [array[j], array[i]];
  }
  return array;
}

function reshuffleRoom() {
  const quotesGrid = document.querySelector(".flash-cards-grid");
  const tracksGrid = document.querySelector(".track-items");
  if (!quotesGrid || !tracksGrid) return;

  // STOP MUSIC when reshuffling
  if (playerAudio) {
    playerAudio.pause();
    playerAudio.currentTime = 0;
    playerAudio.src = "";
  }

  if (playerContainer) {
    playerContainer.style.display = "none";
  }

  const quotes = Array.from(quotesGrid.children);
  const tracks = Array.from(tracksGrid.children);
  shuffleArray(quotes).forEach((el) => quotesGrid.appendChild(el));
  shuffleArray(tracks).forEach((el) => tracksGrid.appendChild(el));
}
