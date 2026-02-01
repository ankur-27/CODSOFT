function playGame(choice) {
  fetch("/play", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ choice: choice })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("choices").innerText =
      `You chose ${data.user.toUpperCase()} | Computer chose ${data.computer.toUpperCase()}`;

    document.getElementById("result").innerText = data.result;
    document.getElementById("userScore").innerText = data.user_score;
    document.getElementById("computerScore").innerText = data.computer_score;
  });
}
