"""
Snake Game - Ultra-Smooth High Performance Web Server & Client
==============================================================
Runs with client-side 60/120 FPS sub-pixel interpolation, instant input response,
cyberpunk neon visual design, particle physics, and Web Audio synthesis.
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import os
from pathlib import Path
from socketserver import ThreadingMixIn
import threading

from snake_game.core.scores import ScoreManager


class ThreadedHTTPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True


_score_manager = ScoreManager("scores.json")

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Snake 2077 - Ultra Deluxe Arcade</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --neon-green: #00FF87;
            --neon-cyan: #60EFFF;
            --neon-pink: #FF007F;
            --neon-gold: #FFD700;
            --neon-purple: #9D4EDD;
            --bg-dark: #070913;
            --panel-glass: rgba(14, 18, 32, 0.75);
            --border-glass: rgba(96, 239, 255, 0.25);
        }

        * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; }
        
        body {
            background: radial-gradient(circle at center, #0f1426 0%, #060810 100%);
            color: #fff;
            font-family: 'Rajdhani', sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            overflow: hidden;
        }

        /* Ambient Glow Background Effect */
        .ambient-glow {
            position: fixed;
            width: 600px;
            height: 600px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(0, 255, 135, 0.08) 0%, rgba(0,0,0,0) 70%);
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            pointer-events: none;
            z-index: 0;
        }

        /* Top Header Bar */
        #top-header {
            width: 1080px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 24px;
            margin-bottom: 12px;
            background: var(--panel-glass);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border-glass);
            border-radius: 14px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
            z-index: 10;
        }

        .brand-title {
            font-family: 'Orbitron', sans-serif;
            font-size: 22px;
            font-weight: 900;
            letter-spacing: 2px;
            background: linear-gradient(135deg, var(--neon-green), var(--neon-cyan));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            display: flex;
            align-items: center;
            gap: 10px;
            text-shadow: 0 0 20px rgba(0, 255, 135, 0.3);
        }

        .stats-cluster {
            display: flex;
            gap: 28px;
        }

        .stat-box {
            display: flex;
            flex-direction: column;
            align-items: flex-end;
        }

        .stat-label {
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1.5px;
            color: #798ba8;
            text-transform: uppercase;
        }

        .stat-number {
            font-family: 'Orbitron', sans-serif;
            font-size: 20px;
            font-weight: 700;
            color: #fff;
        }

        #score-val { color: var(--neon-green); text-shadow: 0 0 10px rgba(0, 255, 135, 0.5); }
        #high-score-val { color: var(--neon-gold); text-shadow: 0 0 10px rgba(255, 215, 0, 0.5); }
        #combo-val { color: var(--neon-cyan); }

        /* Main Game Layout */
        #game-layout {
            display: flex;
            gap: 16px;
            align-items: flex-start;
            z-index: 10;
        }

        /* Viewport Canvas Frame */
        #viewport-wrapper {
            position: relative;
            width: 840px;
            height: 560px;
            background: #090c17;
            border-radius: 16px;
            border: 2px solid rgba(0, 255, 135, 0.4);
            box-shadow: 0 0 40px rgba(0, 255, 135, 0.15), inset 0 0 30px rgba(0, 0, 0, 0.8);
            overflow: hidden;
        }

        canvas {
            width: 840px;
            height: 560px;
            display: block;
        }

        /* Floating Score Text Animation */
        .score-floater {
            position: absolute;
            font-family: 'Orbitron', sans-serif;
            font-weight: bold;
            font-size: 18px;
            pointer-events: none;
            animation: floatUp 0.8s ease-out forwards;
        }

        @keyframes floatUp {
            0% { opacity: 1; transform: translateY(0) scale(1); }
            100% { opacity: 0; transform: translateY(-35px) scale(1.3); }
        }

        /* Overlays (Pause / Game Over) */
        .modal-overlay {
            display: none;
            position: absolute;
            inset: 0;
            background: rgba(6, 8, 15, 0.85);
            backdrop-filter: blur(8px);
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 16px;
            z-index: 50;
            animation: fadeIn 0.2s ease-out;
        }

        @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }

        .modal-title {
            font-family: 'Orbitron', sans-serif;
            font-size: 42px;
            font-weight: 900;
            letter-spacing: 3px;
            text-transform: uppercase;
        }

        .game-over-title {
            color: var(--neon-pink);
            text-shadow: 0 0 30px rgba(255, 0, 127, 0.8);
        }

        .pause-title {
            color: var(--neon-cyan);
            text-shadow: 0 0 30px rgba(96, 239, 255, 0.8);
        }

        .neon-btn {
            font-family: 'Orbitron', sans-serif;
            background: linear-gradient(135deg, var(--neon-green), #00C853);
            color: #000;
            font-size: 15px;
            font-weight: 900;
            letter-spacing: 1px;
            border: none;
            border-radius: 30px;
            padding: 12px 36px;
            cursor: pointer;
            box-shadow: 0 0 25px rgba(0, 255, 135, 0.6);
            transition: all 0.2s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }

        .neon-btn:hover {
            transform: scale(1.08);
            box-shadow: 0 0 35px rgba(0, 255, 135, 0.9);
        }

        /* Right Control Panel */
        #side-panel {
            width: 224px;
            background: var(--panel-glass);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border-glass);
            border-radius: 16px;
            padding: 18px;
            display: flex;
            flex-direction: column;
            gap: 16px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
        }

        .panel-heading {
            font-family: 'Orbitron', sans-serif;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 1.5px;
            color: var(--neon-cyan);
            text-transform: uppercase;
        }

        .pill-group {
            display: flex;
            gap: 6px;
        }

        .pill-btn {
            flex: 1;
            background: #141a2e;
            border: 1px solid #2d3b5e;
            color: #8c9cb8;
            font-family: 'Rajdhani', sans-serif;
            font-size: 13px;
            font-weight: 700;
            padding: 7px 4px;
            border-radius: 8px;
            cursor: pointer;
            text-align: center;
            transition: all 0.15s ease;
        }

        .pill-btn:hover {
            background: #1e2845;
            color: #fff;
            border-color: var(--neon-cyan);
        }

        .pill-btn.active {
            background: linear-gradient(135deg, rgba(0, 255, 135, 0.2), rgba(96, 239, 255, 0.2));
            color: var(--neon-green);
            border-color: var(--neon-green);
            box-shadow: 0 0 12px rgba(0, 255, 135, 0.3);
        }

        /* Touch D-Pad */
        #dpad-grid {
            display: grid;
            grid-template-columns: repeat(3, 44px);
            grid-template-rows: repeat(3, 44px);
            gap: 5px;
            justify-content: center;
            margin-top: 4px;
        }

        .dpad-key {
            background: #141a2e;
            border: 1px solid #2c395c;
            border-radius: 8px;
            color: #fff;
            font-size: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.1s;
        }

        .dpad-key:active {
            background: var(--neon-green);
            color: #000;
            transform: scale(0.92);
        }

        /* Secondary Action Buttons */
        .secondary-btn {
            width: 100%;
            background: #141a2e;
            border: 1px solid #2d3b5e;
            color: #fff;
            font-family: 'Rajdhani', sans-serif;
            font-size: 14px;
            font-weight: 700;
            padding: 9px;
            border-radius: 8px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            transition: 0.15s;
        }

        .secondary-btn:hover {
            background: #202b4a;
            border-color: var(--neon-gold);
            color: var(--neon-gold);
        }

        /* Footer Tooltip Bar */
        #footer-bar {
            margin-top: 12px;
            font-size: 13px;
            color: #687994;
            display: flex;
            gap: 20px;
            z-index: 10;
        }

        .key-hint {
            background: #141a2e;
            border: 1px solid #2d3b5e;
            color: var(--neon-green);
            padding: 2px 7px;
            border-radius: 4px;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="ambient-glow"></div>

    <div id="top-header">
        <div class="brand-title">
            <span>🐍</span> SNAKE 2077
        </div>
        <div class="stats-cluster">
            <div class="stat-box">
                <span class="stat-label">Score</span>
                <span class="stat-number" id="score-val">0</span>
            </div>
            <div class="stat-box">
                <span class="stat-label">High Score</span>
                <span class="stat-number" id="high-score-val">0</span>
            </div>
            <div class="stat-box">
                <span class="stat-label">Length</span>
                <span class="stat-number" id="length-val">4</span>
            </div>
            <div class="stat-box">
                <span class="stat-label">Multiplier</span>
                <span class="stat-number" id="combo-val">1.0x</span>
            </div>
        </div>
    </div>

    <div id="game-layout">
        <div id="viewport-wrapper">
            <canvas id="game-canvas" width="840" height="560"></canvas>

            <!-- Game Over Overlay -->
            <div id="game-over-modal" class="modal-overlay">
                <div class="modal-title game-over-title">CRASHED!</div>
                <div style="font-size: 20px; color: #a4b3cb;">Final Score: <strong id="modal-final-score" style="color:var(--neon-gold); font-family:'Orbitron';">0</strong></div>
                <button class="neon-btn" onclick="game.restart()">PLAY AGAIN (SPACE)</button>
            </div>

            <!-- Pause Overlay -->
            <div id="pause-modal" class="modal-overlay">
                <div class="modal-title pause-title">PAUSED</div>
                <button class="neon-btn" onclick="game.togglePause()">RESUME (SPACE)</button>
            </div>
        </div>

        <div id="side-panel">
            <div>
                <div class="panel-heading" style="margin-bottom: 8px;">Game Mode</div>
                <div class="pill-group">
                    <button class="pill-btn active" id="btn-mode-arcade" onclick="game.setMode('Arcade')">⚡ Arcade</button>
                    <button class="pill-btn" id="btn-mode-classic" onclick="game.setMode('Classic')">🍏 Classic</button>
                    <button class="pill-btn" id="btn-mode-maze" onclick="game.setMode('Maze')">🏰 Maze</button>
                </div>
            </div>

            <div>
                <div class="panel-heading" style="margin-bottom: 8px;">Speed Pace</div>
                <div class="pill-group">
                    <button class="pill-btn" onclick="game.setSpeed(4.5, this)">Relaxed</button>
                    <button class="pill-btn active" onclick="game.setSpeed(5.5, this)">Normal</button>
                    <button class="pill-btn" onclick="game.setSpeed(7.5, this)">Fast</button>
                    <button class="pill-btn" onclick="game.setSpeed(10.0, this)">Turbo</button>
                </div>
            </div>

            <div>
                <div class="panel-heading" style="margin-bottom: 8px;">Snake Skin</div>
                <div class="pill-group">
                    <button class="pill-btn active" onclick="game.setSkin('emerald', this)">Emerald</button>
                    <button class="pill-btn" onclick="game.setSkin('cyber', this)">Cyber</button>
                    <button class="pill-btn" onclick="game.setSkin('gold', this)">Dragon</button>
                </div>
            </div>

            <div>
                <div class="panel-heading" style="margin-bottom: 4px;">Direct Touch</div>
                <div id="dpad-grid">
                    <div></div>
                    <button class="dpad-key" onclick="game.handleInput('UP')">▲</button>
                    <div></div>
                    <button class="dpad-key" onclick="game.handleInput('LEFT')">◀</button>
                    <button class="dpad-key" onclick="game.togglePause()">⏸</button>
                    <button class="dpad-key" onclick="game.handleInput('RIGHT')">▶</button>
                    <div></div>
                    <button class="dpad-key" onclick="game.handleInput('DOWN')">▼</button>
                    <div></div>
                </div>
            </div>

            <button class="secondary-btn" onclick="game.restart()">🔄 Quick Restart</button>
            <button class="secondary-btn" id="sound-btn" onclick="game.toggleSound()">🔊 Audio: ON</button>
        </div>
    </div>

    <div id="footer-bar">
        <span><span class="key-hint">WASD / Arrows</span> Instant Steering</span>
        <span><span class="key-hint">Space</span> Pause / Restart</span>
        <span>🌟 Golden Star (+50)</span>
        <span>❄️ Freeze (Slow Time)</span>
        <span>👻 Ghost (Pass Body)</span>
    </div>

    <script>
        // --- Web Audio Synthesizer ---
        class RetroAudio {
            constructor() {
                this.ctx = null;
                this.enabled = true;
            }

            init() {
                if (!this.ctx) {
                    this.ctx = new (window.AudioContext || window.webkitAudioContext)();
                }
            }

            play(type) {
                if (!this.enabled) return;
                try {
                    this.init();
                    const now = this.ctx.currentTime;
                    const osc = this.ctx.createOscillator();
                    const gain = this.ctx.createGain();
                    osc.connect(gain);
                    gain.connect(this.ctx.destination);

                    if (type === 'eat') {
                        osc.type = 'sine';
                        osc.frequency.setValueAtTime(520, now);
                        osc.frequency.exponentialRampToValueAtTime(1040, now + 0.08);
                        gain.gain.setValueAtTime(0.2, now);
                        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.08);
                        osc.start(now);
                        osc.stop(now + 0.08);
                    } else if (type === 'golden') {
                        osc.type = 'triangle';
                        osc.frequency.setValueAtTime(523.25, now);
                        osc.frequency.setValueAtTime(659.25, now + 0.06);
                        osc.frequency.setValueAtTime(783.99, now + 0.12);
                        osc.frequency.setValueAtTime(1046.50, now + 0.18);
                        gain.gain.setValueAtTime(0.25, now);
                        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.25);
                        osc.start(now);
                        osc.stop(now + 0.25);
                    } else if (type === 'powerup') {
                        osc.type = 'sawtooth';
                        osc.frequency.setValueAtTime(300, now);
                        osc.frequency.exponentialRampToValueAtTime(900, now + 0.15);
                        gain.gain.setValueAtTime(0.18, now);
                        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.15);
                        osc.start(now);
                        osc.stop(now + 0.15);
                    } else if (type === 'crash') {
                        osc.type = 'sawtooth';
                        osc.frequency.setValueAtTime(160, now);
                        osc.frequency.exponentialRampToValueAtTime(30, now + 0.4);
                        gain.gain.setValueAtTime(0.35, now);
                        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.4);
                        osc.start(now);
                        osc.stop(now + 0.4);
                    }
                } catch(e) {}
            }
        }

        // --- Client-Side High-Speed Physics & Game Engine ---
        class SnakeGame {
            constructor() {
                this.canvas = document.getElementById('game-canvas');
                this.ctx = this.canvas.getContext('2d');
                this.audio = new RetroAudio();

                this.cols = 30;
                this.rows = 20;
                this.cellW = this.canvas.width / this.cols;
                this.cellH = this.canvas.height / this.rows;

                this.mode = 'Arcade'; // Arcade, Classic, Maze
                this.baseSpeed = 5.5;
                this.skin = 'emerald';

                this.particles = [];
                this.score = 0;
                this.highScore = 0;
                this.combo = 1.0;
                this.comboTimer = 0;
                this.isPaused = false;
                this.isGameOver = false;

                this.obstacles = new Set();
                this.foodItems = [];
                this.powerupTimer = 0;

                this.initSnake();
                this.setupObstacles();
                this.spawnFood();

                this.inputQueue = [];
                this.lastTickTime = performance.now();
                this.accumulator = 0;
                this.progress = 0; // Fractional step for smooth 60fps interpolation

                this.setupListeners();
                this.fetchHighScore();
                this.renderLoop = this.renderLoop.bind(this);
                requestAnimationFrame(this.renderLoop);
            }

            initSnake() {
                const cx = Math.floor(this.cols / 2);
                const cy = Math.floor(this.rows / 2);
                this.snake = [
                    { x: cx, y: cy, prevX: cx, prevY: cy },
                    { x: cx - 1, y: cy, prevX: cx - 1, prevY: cy },
                    { x: cx - 2, y: cy, prevX: cx - 2, prevY: cy },
                    { x: cx - 3, y: cy, prevX: cx - 3, prevY: cy }
                ];
                this.dir = { x: 1, y: 0 };
                this.growthPending = 0;
                this.ghostTime = 0;
                this.freezeTime = 0;
                this.boostTime = 0;
            }

            setupObstacles() {
                this.obstacles.clear();
                if (this.mode === 'Maze') {
                    // Cross obstacles
                    const cx = Math.floor(this.cols / 2);
                    const cy = Math.floor(this.rows / 2);
                    for (let x = cx - 5; x <= cx + 5; x++) {
                        if (x !== cx) this.obstacles.add(`${x},${cy}`);
                    }
                    for (let y = cy - 4; y <= cy + 4; y++) {
                        if (y !== cy) this.obstacles.add(`${cx},${y}`);
                    }
                }
            }

            spawnFood() {
                const occupied = new Set(this.snake.map(s => `${s.x},${s.y}`));
                this.obstacles.forEach(o => occupied.add(o));
                this.foodItems.forEach(f => occupied.add(`${f.x},${f.y}`));

                const available = [];
                for (let y = 0; y < this.rows; y++) {
                    for (let x = 0; x < this.cols; x++) {
                        if (!occupied.has(`${x},${y}`)) available.push({ x, y });
                    }
                }

                if (available.length > 0) {
                    const spot = available[Math.floor(Math.random() * available.length)];
                    this.foodItems.push({
                        x: spot.x, y: spot.y,
                        type: 'APPLE',
                        points: 10,
                        growth: 1
                    });
                }
            }

            spawnPowerup() {
                const occupied = new Set(this.snake.map(s => `${s.x},${s.y}`));
                this.obstacles.forEach(o => occupied.add(o));
                this.foodItems.forEach(f => occupied.add(`${f.x},${f.y}`));

                const available = [];
                for (let y = 0; y < this.rows; y++) {
                    for (let x = 0; x < this.cols; x++) {
                        if (!occupied.has(`${x},${y}`)) available.push({ x, y });
                    }
                }

                if (available.length === 0) return;
                const spot = available[Math.floor(Math.random() * available.length)];
                const roll = Math.random();
                let pType = 'GOLDEN';
                let pts = 50;

                if (roll < 0.35) { pType = 'GOLDEN'; pts = 50; }
                else if (roll < 0.60) { pType = 'FREEZE'; pts = 20; }
                else if (roll < 0.80) { pType = 'BOOST'; pts = 25; }
                else { pType = 'GHOST'; pts = 35; }

                this.foodItems.push({
                    x: spot.x, y: spot.y,
                    type: pType,
                    points: pts,
                    growth: (pType === 'GOLDEN' ? 2 : 1),
                    life: 8.0,
                    maxLife: 8.0
                });
            }

            handleInput(dirStr) {
                if (this.isGameOver) return;
                let nd = null;
                if (dirStr === 'UP') nd = { x: 0, y: -1 };
                else if (dirStr === 'DOWN') nd = { x: 0, y: 1 };
                else if (dirStr === 'LEFT') nd = { x: -1, y: 0 };
                else if (dirStr === 'RIGHT') nd = { x: 1, y: 0 };

                if (!nd) return;
                const last = this.inputQueue.length > 0 ? this.inputQueue[this.inputQueue.length - 1] : this.dir;
                // Prevent immediate reverse
                if (last.x + nd.x === 0 && last.y + nd.y === 0) return;
                if (last.x === nd.x && last.y === nd.y) return;

                if (this.inputQueue.length < 3) {
                    this.inputQueue.push(nd);
                }
            }

            step() {
                if (this.isGameOver || this.isPaused) return;

                if (this.inputQueue.length > 0) {
                    this.dir = this.inputQueue.shift();
                }

                const head = this.snake[0];
                const nx = head.x + this.dir.x;
                const ny = head.y + this.dir.y;

                // 1. Boundary Check
                if (nx < 0 || nx >= this.cols || ny < 0 || ny >= this.rows) {
                    if (this.ghostTime <= 0) {
                        this.triggerGameOver();
                        return;
                    }
                }

                const wrappedX = (nx + this.cols) % this.cols;
                const wrappedY = (ny + this.rows) % this.rows;

                // 2. Obstacle Check
                if (this.obstacles.has(`${wrappedX},${wrappedY}`) && this.ghostTime <= 0) {
                    this.triggerGameOver();
                    return;
                }

                // 3. Self-Collision Check
                const willCollide = this.snake.slice(0, -1).some(seg => seg.x === wrappedX && seg.y === wrappedY);
                if (willCollide && this.ghostTime <= 0) {
                    this.triggerGameOver();
                    return;
                }

                // Advance segments with prev history for interpolation
                for (const seg of this.snake) {
                    seg.prevX = seg.x;
                    seg.prevY = seg.y;
                }

                const newHead = { x: wrappedX, y: wrappedY, prevX: head.x, prevY: head.y };
                this.snake.unshift(newHead);

                // Food Check
                let eatenIdx = this.foodItems.findIndex(f => f.x === wrappedX && f.y === wrappedY);
                if (eatenIdx >= 0) {
                    const food = this.foodItems.splice(eatenIdx, 1)[0];
                    this.growthPending += food.growth;
                    const gained = Math.round(food.points * this.combo);
                    this.score += gained;
                    this.combo = Math.min(4.0, +(this.combo + 0.2).toFixed(1));
                    this.comboTimer = 4.0;

                    this.createExplosion(wrappedX * this.cellW + this.cellW/2, wrappedY * this.cellH + this.cellH/2, food.type);

                    if (food.type === 'GOLDEN') {
                        this.audio.play('golden');
                    } else if (food.type === 'FREEZE') {
                        this.freezeTime = 7.0;
                        this.audio.play('powerup');
                    } else if (food.type === 'GHOST') {
                        this.ghostTime = 5.0;
                        this.audio.play('powerup');
                    } else if (food.type === 'BOOST') {
                        this.boostTime = 6.0;
                        this.audio.play('powerup');
                    } else {
                        this.audio.play('eat');
                    }

                    if (!this.foodItems.some(f => f.type === 'APPLE')) {
                        this.spawnFood();
                    }
                }

                if (this.growthPending > 0) {
                    this.growthPending--;
                } else {
                    this.snake.pop();
                }
            }

            createExplosion(x, y, type) {
                let color = '#FF1744';
                if (type === 'GOLDEN') color = '#FFD700';
                else if (type === 'FREEZE') color = '#00E5FF';
                else if (type === 'GHOST') color = '#D500F9';

                for (let i = 0; i < 14; i++) {
                    const angle = Math.random() * Math.PI * 2;
                    const speed = Math.random() * 5 + 2;
                    this.particles.push({
                        x, y,
                        vx: Math.cos(angle) * speed,
                        vy: Math.sin(angle) * speed,
                        color,
                        alpha: 1.0,
                        size: Math.random() * 4 + 2
                    });
                }
            }

            triggerGameOver() {
                this.isGameOver = true;
                this.audio.play('crash');
                document.getElementById('modal-final-score').innerText = this.score;
                document.getElementById('game-over-modal').style.display = 'flex';
                this.saveScore();
            }

            restart() {
                this.score = 0;
                this.combo = 1.0;
                this.comboTimer = 0;
                this.isGameOver = false;
                this.isPaused = false;
                document.getElementById('game-over-modal').style.display = 'none';
                document.getElementById('pause-modal').style.display = 'none';
                this.foodItems = [];
                this.initSnake();
                this.setupObstacles();
                this.spawnFood();
            }

            togglePause() {
                if (this.isGameOver) return;
                this.isPaused = !this.isPaused;
                document.getElementById('pause-modal').style.display = this.isPaused ? 'flex' : 'none';
            }

            setMode(mode) {
                this.mode = mode;
                document.querySelectorAll('#btn-mode-arcade, #btn-mode-classic, #btn-mode-maze').forEach(b => b.classList.remove('active'));
                document.getElementById(`btn-mode-${mode.toLowerCase()}`).classList.add('active');
                this.restart();
            }

            setSpeed(speed, btn) {
                this.baseSpeed = speed;
                btn.parentElement.querySelectorAll('.pill-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
            }

            setSkin(skin, btn) {
                this.skin = skin;
                btn.parentElement.querySelectorAll('.pill-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
            }

            toggleSound() {
                this.audio.enabled = !this.audio.enabled;
                document.getElementById('sound-btn').innerText = this.audio.enabled ? '🔊 Audio: ON' : '🔈 Audio: OFF';
            }

            async fetchHighScore() {
                try {
                    const res = await fetch('/api/scores');
                    const data = await res.json();
                    if (data && data.high_score) {
                        this.highScore = data.high_score;
                    }
                } catch(e) {}
            }

            async saveScore() {
                if (this.score > this.highScore) {
                    this.highScore = this.score;
                }
                try {
                    await fetch('/api/scores', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ score: this.score, length: this.snake.length, mode: this.mode })
                    });
                } catch(e) {}
            }

            setupListeners() {
                window.addEventListener('keydown', (e) => {
                    const k = e.key.toUpperCase();
                    if (['ARROWUP', 'W'].includes(k)) { e.preventDefault(); this.handleInput('UP'); }
                    else if (['ARROWDOWN', 'S'].includes(k)) { e.preventDefault(); this.handleInput('DOWN'); }
                    else if (['ARROWLEFT', 'A'].includes(k)) { e.preventDefault(); this.handleInput('LEFT'); }
                    else if (['ARROWRIGHT', 'D'].includes(k)) { e.preventDefault(); this.handleInput('RIGHT'); }
                    else if (k === ' ' || k === 'SPACEBAR') {
                        e.preventDefault();
                        if (this.isGameOver) this.restart();
                        else this.togglePause();
                    }
                });
            }

            renderLoop(now) {
                const dt = Math.min(0.05, (now - this.lastTickTime) / 1000);
                this.lastTickTime = now;

                if (!this.isPaused && !this.isGameOver) {
                    // Update active timers
                    if (this.ghostTime > 0) this.ghostTime = Math.max(0, this.ghostTime - dt);
                    if (this.freezeTime > 0) this.freezeTime = Math.max(0, this.freezeTime - dt);
                    if (this.boostTime > 0) this.boostTime = Math.max(0, this.boostTime - dt);

                    if (this.comboTimer > 0) {
                        this.comboTimer -= dt;
                        if (this.comboTimer <= 0) this.combo = 1.0;
                    }

                    // Decay power-up items
                    for (let i = this.foodItems.length - 1; i >= 0; i--) {
                        const f = this.foodItems[i];
                        if (f.life !== undefined) {
                            f.life -= dt;
                            if (f.life <= 0) this.foodItems.splice(i, 1);
                        }
                    }

                    // Spawn arcade powerups
                    if (this.mode === 'Arcade') {
                        this.powerupTimer += dt;
                        if (this.powerupTimer >= 7.5 && this.foodItems.length < 3) {
                            this.powerupTimer = 0;
                            if (Math.random() < 0.7) this.spawnPowerup();
                        }
                    }

                    // Effective tick step rate
                    let effectiveSpeed = this.baseSpeed + (this.score / 150) * 0.2;
                    if (this.freezeTime > 0) effectiveSpeed *= 0.55;
                    else if (this.boostTime > 0) effectiveSpeed *= 1.3;

                    const stepInterval = 1.0 / effectiveSpeed;
                    this.accumulator += dt;

                    while (this.accumulator >= stepInterval) {
                        this.accumulator -= stepInterval;
                        this.step();
                    }

                    this.progress = this.accumulator / stepInterval;
                }

                this.render();
                requestAnimationFrame(this.renderLoop);
            }

            render() {
                const ctx = this.ctx;
                const cw = this.cellW;
                const ch = this.cellH;

                // 1. Draw Subtle Tech Grid Background
                ctx.fillStyle = '#080a14';
                ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);

                ctx.strokeStyle = 'rgba(30, 42, 68, 0.4)';
                ctx.lineWidth = 1;
                for (let x = 0; x <= this.canvas.width; x += cw) {
                    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, this.canvas.height); ctx.stroke();
                }
                for (let y = 0; y <= this.canvas.height; y += ch) {
                    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(this.canvas.width, y); ctx.stroke();
                }

                // 2. Draw Obstacles
                ctx.fillStyle = '#26334d';
                ctx.strokeStyle = '#4a628a';
                ctx.lineWidth = 2;
                this.obstacles.forEach(coord => {
                    const [ox, oy] = coord.split(',').map(Number);
                    ctx.fillRect(ox * cw + 1, oy * ch + 1, cw - 2, ch - 2);
                    ctx.strokeRect(ox * cw + 1, oy * ch + 1, cw - 2, ch - 2);
                });

                // 3. Draw Food & Power-Ups with Glowing Halo
                for (const f of this.foodItems) {
                    const fx = f.x * cw + cw / 2;
                    const fy = f.y * ch + ch / 2;
                    const r = (cw / 2) - 2;

                    ctx.save();
                    if (f.type === 'GOLDEN') {
                        ctx.fillStyle = '#FFD700';
                        ctx.shadowColor = '#FFD700';
                        ctx.shadowBlur = 18;
                        ctx.beginPath(); ctx.arc(fx, fy, r, 0, Math.PI * 2); ctx.fill();
                        ctx.fillStyle = '#000';
                        ctx.font = 'bold 12px Orbitron';
                        ctx.textAlign = 'center';
                        ctx.fillText('★', fx, fy + 4);
                    } else if (f.type === 'FREEZE') {
                        ctx.fillStyle = '#60EFFF';
                        ctx.shadowColor = '#60EFFF';
                        ctx.shadowBlur = 15;
                        ctx.beginPath(); ctx.arc(fx, fy, r, 0, Math.PI * 2); ctx.fill();
                        ctx.fillStyle = '#000';
                        ctx.font = 'bold 11px Arial';
                        ctx.textAlign = 'center';
                        ctx.fillText('❄', fx, fy + 4);
                    } else if (f.type === 'GHOST') {
                        ctx.fillStyle = '#D500F9';
                        ctx.shadowColor = '#D500F9';
                        ctx.shadowBlur = 15;
                        ctx.beginPath(); ctx.arc(fx, fy, r, 0, Math.PI * 2); ctx.fill();
                        ctx.fillStyle = '#FFF';
                        ctx.font = 'bold 11px Arial';
                        ctx.textAlign = 'center';
                        ctx.fillText('👻', fx, fy + 4);
                    } else {
                        // Glossy Neon Apple
                        ctx.fillStyle = '#FF1744';
                        ctx.shadowColor = '#FF1744';
                        ctx.shadowBlur = 12;
                        ctx.beginPath(); ctx.arc(fx, fy, r, 0, Math.PI * 2); ctx.fill();
                        ctx.fillStyle = '#00FF87';
                        ctx.fillRect(fx - 1, fy - r - 2, 2, 4);
                    }
                    ctx.restore();
                }

                // 4. Draw Smooth Interpolated Snake Body
                const p = Math.min(1.0, this.progress);
                const isGhost = this.ghostTime > 0;
                const isFrozen = this.freezeTime > 0;

                for (let i = this.snake.length - 1; i >= 0; i--) {
                    const seg = this.snake[i];
                    // Sub-pixel linear interpolation between previous and current tile
                    let ix = seg.prevX + (seg.x - seg.prevX) * p;
                    let iy = seg.prevY + (seg.y - seg.prevY) * p;

                    // Fix wrapping visual glitch
                    if (Math.abs(seg.x - seg.prevX) > 1) ix = seg.x;
                    if (Math.abs(seg.y - seg.prevY) > 1) iy = seg.y;

                    const sx = ix * cw;
                    const sy = iy * ch;

                    ctx.save();
                    if (isGhost) {
                        ctx.fillStyle = 'rgba(213, 0, 249, 0.55)';
                        ctx.shadowColor = '#D500F9';
                        ctx.shadowBlur = 15;
                    } else if (isFrozen) {
                        ctx.fillStyle = '#00E5FF';
                        ctx.shadowColor = '#00E5FF';
                        ctx.shadowBlur = 12;
                    } else {
                        if (this.skin === 'cyber') {
                            const ratio = i / Math.max(1, this.snake.length);
                            ctx.fillStyle = (i === 0) ? '#60EFFF' : `rgb(${Math.round(40 + ratio * 180)}, ${Math.round(200 - ratio * 100)}, 255)`;
                            ctx.shadowColor = '#60EFFF';
                            ctx.shadowBlur = (i === 0 ? 16 : 8);
                        } else if (this.skin === 'gold') {
                            const ratio = i / Math.max(1, this.snake.length);
                            ctx.fillStyle = (i === 0) ? '#FFD700' : `rgb(255, ${Math.round(180 - ratio * 100)}, 0)`;
                            ctx.shadowColor = '#FFD700';
                            ctx.shadowBlur = (i === 0 ? 16 : 8);
                        } else { // Emerald
                            const ratio = i / Math.max(1, this.snake.length);
                            ctx.fillStyle = (i === 0) ? '#00FF87' : `rgb(0, ${Math.round(220 - ratio * 120)}, ${Math.round(100 + ratio * 60)})`;
                            ctx.shadowColor = '#00FF87';
                            ctx.shadowBlur = (i === 0 ? 16 : 8);
                        }
                    }

                    ctx.beginPath();
                    ctx.roundRect(sx + 1, sy + 1, cw - 2, ch - 2, (i === 0 ? 7 : 4));
                    ctx.fill();

                    // Glowing Head Eyes
                    if (i === 0) {
                        ctx.fillStyle = '#000';
                        const hx = sx + cw / 2;
                        const hy = sy + ch / 2;
                        const dx = this.dir.x;
                        const dy = this.dir.y;
                        ctx.beginPath();
                        if (dx !== 0) {
                            ctx.arc(hx + dx * 4, hy - 4, 2.5, 0, Math.PI * 2);
                            ctx.arc(hx + dx * 4, hy + 4, 2.5, 0, Math.PI * 2);
                        } else {
                            ctx.arc(hx - 4, hy + dy * 4, 2.5, 0, Math.PI * 2);
                            ctx.arc(hx + 4, hy + dy * 4, 2.5, 0, Math.PI * 2);
                        }
                        ctx.fill();
                    }
                    ctx.restore();
                }

                // 5. Update & Draw Particles
                for (let i = this.particles.length - 1; i >= 0; i--) {
                    const pt = this.particles[i];
                    pt.x += pt.vx;
                    pt.y += pt.vy;
                    pt.alpha -= 0.035;
                    if (pt.alpha <= 0) {
                        this.particles.splice(i, 1);
                        continue;
                    }
                    ctx.save();
                    ctx.fillStyle = pt.color;
                    ctx.globalAlpha = pt.alpha;
                    ctx.shadowColor = pt.color;
                    ctx.shadowBlur = 8;
                    ctx.beginPath();
                    ctx.arc(pt.x, pt.y, pt.size, 0, Math.PI * 2);
                    ctx.fill();
                    ctx.restore();
                }

                // 6. Update UI Numbers
                document.getElementById('score-val').innerText = this.score;
                document.getElementById('high-score-val').innerText = Math.max(this.score, this.highScore);
                document.getElementById('length-val').innerText = this.snake.length;
                document.getElementById('combo-val').innerText = `${this.combo}x`;
            }
        }

        const game = new SnakeGame();
    </script>
</body>
</html>
"""


class SnakeWebHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode("utf-8"))
        elif self.path == "/api/scores":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            data = {
                "high_score": _score_manager.get_top_score(),
                "top_scores": [
                    {"name": s.player_name, "score": s.score, "length": s.length, "mode": s.mode}
                    for s in _score_manager.high_scores[:5]
                ]
            }
            self.wfile.write(json.dumps(data).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == "/api/scores":
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")
            try:
                data = json.loads(body)
                _score_manager.add_score("Player", int(data.get("score", 0)), int(data.get("length", 4)), data.get("mode", "Arcade"))
            except Exception:
                pass
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status":"ok"}')
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass


def run_snake_web_server(port: int = 8080):
    server_address = ("", port)
    httpd = ThreadedHTTPServer(server_address, SnakeWebHandler)
    print(f"[SNAKE 2077] Ultra-Smooth Snake Web Arcade listening on http://localhost:{port}")
    httpd.serve_forever()


if __name__ == "__main__":
    run_snake_web_server(8080)
