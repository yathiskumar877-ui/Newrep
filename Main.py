
from flask import Flask, render_template_string
import os

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>XO Game</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            background: #151525;
            color: white;
            font-family: Arial;
            text-align: center;
            padding: 25px;
        }
        h1 { color: #00e5ff; }
        .board {
            display: grid;
            grid-template-columns: repeat(3, 90px);
            gap: 8px;
            justify-content: center;
            margin: 30px auto;
        }
        .cell {
            width: 90px;
            height: 90px;
            font-size: 40px;
            font-weight: bold;
            border: 0;
            border-radius: 12px;
            background: #292943;
            color: white;
        }
        button:active { background: #444466; }
        #status { font-size: 20px; margin: 20px; }
        .reset {
            padding: 12px 25px;
            background: #00bcd4;
            color: black;
            border: none;
            border-radius: 8px;
            font-size: 17px;
        }
    </style>
</head>
<body>

<h1> XO GAME </h1>
<p>Two Player Game</p>

<div id="status">Player X Turn</div>

<div class="board">
    <button class="cell" onclick="play(0)"></button>
    <button class="cell" onclick="play(1)"></button>
    <button class="cell" onclick="play(2)"></button>
    <button class="cell" onclick="play(3)"></button>
    <button class="cell" onclick="play(4)"></button>
    <button class="cell" onclick="play(5)"></button>
    <button class="cell" onclick="play(6)"></button>
    <button class="cell" onclick="play(7)"></button>
    <button class="cell" onclick="play(8)"></button>
</div>

<button class="reset" onclick="resetGame()">Restart Game</button>

<script>
let board = ["","","","","","","","",""];
let player = "X";
let gameOver = false;

const cells = document.querySelectorAll(".cell");

const wins = [
    [0,1,2], [3,4,5], [6,7,8],
    [0,3,6], [1,4,7], [2,5,8],
    [0,4,8], [2,4,6]
];

function play(i) {
    if (board[i] !== "" || gameOver) return;

    board[i] = player;
    cells[i].textContent = player;

    let won = wins.some(line =>
        line.every(index => board[index] === player)
    );

    if (won) {
        document.getElementById("status").textContent =
            "Player " + player + " Wins!";
        gameOver = true;
        return;
    }

    if (board.every(cell => cell !== "")) {
        document.getElementById("status").textContent = "Game Draw!";
        gameOver = true;
        return;
    }

    player = player === "X" ? "O" : "X";
    document.getElementById("status").textContent =
        "Player " + player + " Turn";
}

function resetGame() {
    board = ["","","","","","","","",""];
    player = "X";
    gameOver = false;

    cells.forEach(cell => cell.textContent = "");

    document.getElementById("status").textContent =
        "Player X Turn";
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
