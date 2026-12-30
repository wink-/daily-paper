/* The Daily Paper: the brief's one script.
   The Test badge of "Lab angles: try next" is a button: clicking it copies that item's
   editor-authored test prompt, which the page holds in a hidden pre beside it, to the
   clipboard. The editor inlines this file verbatim into every edition's one script
   element, and scripts/check_edition.py holds the page to it, byte for byte. The script
   reads nothing and sends nothing anywhere: it only copies text the page already holds. */
(function () {
  "use strict";
  var BADGE = "Test";
  var COPIED = "Copied";
  var FAILED = "Copy failed";
  var BACK_IN = 2000; // how long the button keeps its answer, in milliseconds

  function statusOf(button) {
    var item = button.closest("li");
    return item ? item.querySelector(".copy-status") : null;
  }

  function say(button, message) {
    var status = statusOf(button);
    if (status) {
      status.textContent = message;
    }
  }

  function mark(button, label, message) {
    button.textContent = label;
    say(button, message);
    if (button.badgeTimer) {
      clearTimeout(button.badgeTimer);
    }
    button.badgeTimer = setTimeout(function () {
      button.textContent = BADGE;
    }, BACK_IN);
  }

  // When the copy will not happen, the prompt is shown, so the reader can copy it by hand.
  function byHand(button, prompt) {
    mark(button, FAILED, "Copy failed. The test prompt is shown below: select it and copy it yourself.");
    if (prompt) {
      prompt.hidden = false;
    }
  }

  function legacyCopy(text) {
    var box = document.createElement("textarea");
    box.value = text;
    box.setAttribute("readonly", "");
    box.style.position = "fixed";
    box.style.opacity = "0";
    document.body.appendChild(box);
    box.select();
    var copied = false;
    try {
      copied = document.execCommand("copy");
    } catch (error) {
      copied = false;
    }
    document.body.removeChild(box);
    return copied;
  }

  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).then(function () {
        return true;
      }, function () {
        return legacyCopy(text);
      });
    }
    return Promise.resolve(legacyCopy(text));
  }

  document.addEventListener("click", function (event) {
    var origin = event.target;
    var button = origin && origin.closest ? origin.closest("button.copy-test") : null;
    if (!button) {
      return;
    }
    var prompt = document.getElementById(button.getAttribute("data-copy-target") || "");
    var text = prompt ? prompt.textContent : "";
    if (!text) {
      byHand(button, prompt);
      return;
    }
    copy(text).then(function (ok) {
      if (ok) {
        mark(button, COPIED, "The test prompt is copied. Paste it into the composer.");
      } else {
        byHand(button, prompt);
      }
    });
  });
})();
