const contents = document.querySelector("[data-course-contents]");
if (contents) {
  const desktop = window.matchMedia("(min-width: 60em)");
  contents.open = desktop.matches;
  contents.addEventListener("click", (event) => {
    if (!desktop.matches && event.target.closest("a")) {
      contents.open = false;
    }
  });
}

/* Load YouTube only after the learner chooses to play a video. */
document.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-youtube-id]");
  if (!button) return;
  const id = button.dataset.youtubeId;
  if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;

  const frame = document.createElement("iframe");
  frame.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0`;
  frame.title = button.dataset.videoTitle;
  frame.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
  frame.allowFullscreen = true;
  frame.referrerPolicy = "strict-origin-when-cross-origin";
  frame.tabIndex = 0;
  button.replaceWith(frame);
  frame.focus();
});
