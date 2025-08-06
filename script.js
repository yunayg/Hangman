const MAX_WRONG = 5;
let wrong = 0;
const statusDiv = document.getElementById('status');
function initGame() {
  wrong = 0;
  statusDiv.textContent = `Chances: ${MAX_WRONG - wrong}`;
}
function handleGuess(letter, btn) {
  btn.disabled = true;
  if (secret.includes(letter)) {
    guessed.add(letter);
    updateWord();
  } else {
    wrong++;
    statusDiv.textContent = `Chances left: ${MAX_WRONG - wrong}`;
    if (wrong >= MAX_WRONG) {
      messageDiv.textContent = `Game over! The word was ${secret}`;
      endGame();
    }
  }
}
