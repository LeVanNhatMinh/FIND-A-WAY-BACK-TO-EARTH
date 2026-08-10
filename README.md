# 🚀 FIND A WAY BACK TO EARTH (TÌM ĐƯỜNG VỀ TRÁI ĐẤT)

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Game Engine](https://img.shields.io/badge/Engine-Pygame-green.svg)](https://www.pygame.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An action-packed 2D sci-fi parkour platformer game built with **Python** & **Pygame**. Embark on a perilous cosmic journey across 20 intense levels, overcome deadly hazards, battle cyber bosses, master special power-ups, and uncover the mystery behind the universe!

---

## 🌟 Story & Overview

Lost in the far reaches of deep space, our protagonist must navigate through hazardous alien arenas, high-speed energy chasers, and futuristic fortress defense systems to find the portal back home to Earth. 

Upon conquering the final boss and completing Level 20, players transition into a mysterious stage **`???`**, encountering an enigmatic figure who reveals that the journey is far from over...

---

## 🔥 Key Features

### 🌌 20 Handcrafted Levels + Mystery Chapter
- **Levels 1–9**: Fundamentals of precision parkour, long gaps, spike pits, and bounce pads.
- **Level 10 & 14, 17, 19**: **Chaser Rush** — Race against an unstoppable pursuing laser energy wall!
- **Level 11 & 16**: **Time Trials** — Race against the countdown timer to reach the exit portal.
- **Level 7, 8, 12, 15, 18, 20**: **Boss Arenas** — Encounter escalating cyber bosses firing projectile spreads.
- **Màn Bí Ẩn `???`**: Post-victory interactive story chapter with dynamic dialogue UI and the **World 2 Portal** reveal.

### 🛡️ Dynamic Perk / Upgrade System
After clearing levels, choose from randomised power-ups to customize your playstyle:
- ⚡ **Double Jump**: Perform a second leap mid-air to reach high ledges.
- 💨 **Dash**: Burst forward horizontally at high speeds (`Shift` key).
- 🛡️ **Shield**: Activate a 5-second energy invincibility aura (`R` key).
- ♥️ **+1 Life**: Gain extra heart lives (Up to 4 Max Lives).

### 🕹️ Custom HUD & Dynamic UI
- Real-time **Top-Right HUD** displaying all actively selected perks and shield cooldowns.
- Active blue energy shield aura rendered around the player character.
- Warning banners for pursuing chaser walls and countdown timers.
- Dark glassmorphism dialogue box UI during lore encounters.

---

## ⌨️ Controls & How to Play

| Action | Keyboard Binding |
| :--- | :--- |
| **Move Left / Right** | `A` / `D` or `Left Arrow` / `Right Arrow` |
| **Jump / Double Jump** | `Space` / `W` / `Up Arrow` |
| **Dash (if unlocked)** | `Left Shift` / `Right Shift` |
| **Activate Shield (if unlocked)** | `R` Key |
| **Confirm / Progress Dialogue** | `Space` / `Enter` |

---

## 🛠️ Installation & Setup

### Prerequisites
- [Python 3.8+](https://www.python.org/downloads/)
- `pygame` library

### Step-by-Step Installation

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/LeVanNhatMinh/FIND-A-WAY-BACK-TO-EARTH.git
   cd FIND-A-WAY-BACK-TO-EARTH
   ```

2. **Install Dependencies:**
   ```bash
   pip install pygame
   ```

3. **Run the Game:**
   ```bash
   python gameparkour/main.py
   ```

---

## 📁 Project Architecture

```
FIND-A-WAY-BACK-TO-EARTH/
├── assets/                       # Game sprites, backgrounds, audio & fonts
│   ├── download.png              # Player character sprite
│   ├── download (1).png          # Boss / NPC sprite
│   ├── Screenshot 2026-08-05.png # Goal / Portal tile sprite
│   ├── parkour1.png              # Main menu background
│   └── dV4UhH.png                # Gameplay background
├── gameparkour/                  # Core Python Source Code
│   ├── main.py                   # Game loop, state machine & UI HUD
│   ├── level.py                  # Level tilemap parser & collision detection
│   ├── player.py                 # Player physics, movement & abilities
│   ├── boss.py                   # Boss AI behaviors & projectiles
│   └── settings.py               # Game constants, colors & tile sizes
└── README.md                     # Project documentation
```

---

## 👾 Enemy & Boss Roster

- 👾 **Standard Boss (`O`)**: Fires single targeted energy blasts at the player.
- ⚡ **Super Boss (`M`)**: Flies in sine-wave motions and fires 3-bullet spread barrages.
- 🤖 **Mega Cyber Robot (`K`)**: Large cybernetic behemoth launching rapid 5-bullet fan barrages.
- 🔴 **Chaser Wall**: An invincible laser energy wall moving continuously from left to right.

---

## 📜 Credits & License

- **Developer**: LeVanNhatMinh
- **Repository**: [https://github.com/LeVanNhatMinh/FIND-A-WAY-BACK-TO-EARTH](https://github.com/LeVanNhatMinh/FIND-A-WAY-BACK-TO-EARTH)
- **License**: Distributed under the MIT License.
