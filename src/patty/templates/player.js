/* Progressive enhancement for the podcast page.
 *
 * Baseline (this file absent or JS disabled): each episode is a plain link to its
 * audio file. This script upgrades those links into a single persistent "now playing"
 * bar backed by one shared <audio> element — so playback survives scrolling and only
 * one media element ever exists, regardless of episode count.
 *
 * Trimmed from Richard's player: no per-card glyph flip (active episode shown via the
 * .is-playing CSS class only) and no data-src attribute (the link's href is the source).
 */
(function () {
    "use strict";

    var audio = document.getElementById("audio");
    var player = document.getElementById("player");
    var playerPlay = document.getElementById("player-play");
    var playerTitle = document.getElementById("player-title");
    var playerSeek = document.getElementById("player-seek");
    var playerCurrent = document.getElementById("player-current");
    var playerDuration = document.getElementById("player-duration");

    function formatTime(seconds) {
        var total = Math.floor(seconds);
        var hrs = Math.floor(total / 3600);
        var min = Math.floor((total % 3600) / 60);
        var sec = total % 60;
        var pad = sec < 10 ? "0" : "";
        if (hrs > 0) {
            var padMin = min < 10 ? "0" : "";
            return hrs + ":" + padMin + min + ":" + pad + sec;
        }
        return min + ":" + pad + sec;
    }

    // Single source of truth: reflect the audio element's state onto the bar button.
    function render() {
        playerPlay.textContent = audio.paused ? "▶" : "❚❚";
        playerPlay.setAttribute("aria-label", audio.paused ? "Play" : "Pause");
    }

    function setActive(article) {
        var prev = document.querySelector(".episode.is-playing");
        if (prev) prev.classList.remove("is-playing");
        if (article) article.classList.add("is-playing");
    }

    function loadEpisode(article, src) {
        audio.src = src;
        playerTitle.textContent = article.querySelector(".episode-title").textContent;
        player.hidden = false;
        document.body.classList.add("player-open");
        setActive(article);
        audio.play().catch(function () {});
    }

    function toggle() {
        if (audio.paused) {
            audio.play().catch(function () {});
        } else {
            audio.pause();
        }
    }

    // Delegated: one listener for every episode, scoped to the play link.
    // Cancel the navigation — the link is the no-JS fallback, not what we want here.
    document.addEventListener("click", function (e) {
        var link = e.target.closest(".episode-play");
        if (!link) return;
        e.preventDefault();
        var article = link.closest(".episode");
        if (article.classList.contains("is-playing")) {
            toggle();
        } else {
            loadEpisode(article, link.getAttribute("href"));
        }
    });

    playerPlay.addEventListener("click", toggle);
    audio.addEventListener("play", render);
    audio.addEventListener("pause", render);

    audio.addEventListener("timeupdate", function () {
        playerCurrent.textContent = formatTime(audio.currentTime);
        if (audio.duration) {
            playerSeek.value = (audio.currentTime / audio.duration) * 100;
        }
    });

    audio.addEventListener("loadedmetadata", function () {
        playerDuration.textContent = formatTime(audio.duration);
        playerSeek.value = 0;
    });

    playerSeek.addEventListener("input", function () {
        if (audio.duration) {
            audio.currentTime = (playerSeek.value / 100) * audio.duration;
        }
    });
})();
