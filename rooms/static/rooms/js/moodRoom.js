let activeTrack = null;
const playerContainer = document.getElementById("player-container");
const playerAudio = document.getElementById("player-audio");

document.querySelectorAll(".track-item").forEach((trackBtn) => {
  trackBtn.addEventListener("click", () => {
    const file = trackBtn.dataset.file;
    if (!file) return;

    const trackId = trackBtn.dataset.id;

    activeTrack = trackId;

    // Load MP3 into audio player
    playerAudio.src = file;
    playerAudio.play();

    // Show player
    playerContainer.style.display = "block";

    playerContainer.querySelector(".player-title").innerText =
      trackBtn.querySelector(".track-title").innerText;

    playerContainer.querySelector(".player-artist").innerText =
      trackBtn.querySelector(".track-artist").innerText;

    document.getElementById("save-track-id").value = trackId;
  });
});

function closePlayer() {
  playerAudio.pause();
  playerAudio.src = "";
  playerContainer.style.display = "none";
}

// AUTOPLAY FROM SEARCH
const params = new URLSearchParams(window.location.search);
const playId = params.get("play");

if (playId) {
  const trackToPlay = document.querySelector(
    `.track-item[data-id="${playId}"]`
  );

  if (trackToPlay) {
    setTimeout(() => {
      trackToPlay.click();
      trackToPlay.classList.add("active-track");
      trackToPlay.scrollIntoView({ behavior: "smooth", block: "center" });
    }, 300);
  }
}
