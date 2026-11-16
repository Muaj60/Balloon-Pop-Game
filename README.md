# Balloon Pop Game

A 2D arcade-style balloon popping game built with **Python** and **Pygame** as an
individual lab project for the **Computer Graphics and Design** course.

## Student Info
| | |
|---|---|
| **Name** | Muaj |
| **Student ID** | 11230321449 |
| **Course** | Computer Graphics and Design Lab |
| **Project Type** | Individual |

## Project Overview
Colorful balloons of different sizes and speeds float upward from the bottom of
the screen. The player pops as many balloons as possible with mouse clicks before
the timer runs out. Balloons that escape through the top of the screen are
counted as missed. When time is over, the final score is shown and the player can
restart the game.

The goal of this project is to demonstrate core Computer Graphics concepts
through a simple and fun game.

## Computer Graphics Concepts
| Concept | How it will be used in the game |
|---|---|
| 2D shape drawing | Balloons drawn with ellipses, circles (shine) and lines (string) |
| Object movement | Balloons rise upward at random speeds |
| Animation | Smooth side-to-side sway using a sine wave at 60 FPS |
| Mouse interaction | Left click pops a balloon |
| Collision detection | Click position is tested against the balloon's elliptical area |
| Particle effect | Small particles scatter when a balloon pops |
| Game loop | Event handling, update and render cycle |
| Score and timer | Score, missed counter and a 60-second countdown |

## Gameplay
1. Balloons appear at random positions at the bottom and rise upward.
2. Click a balloon with the left mouse button to pop it.
3. The game ends when the 60-second timer reaches zero.
4. Press **R** to play again.

## Scoring
- Each popped balloon: **+10 points**
- Balloons that leave the screen are added to the **Missed** counter

## Controls
| Key / Action | Function |
|---|---|
| Left mouse click | Pop a balloon |
| R | Restart after game over |
| Close window | Exit the game |

## Features
- [ ] Random balloon size, color and speed
- [ ] Balloon rising and swaying animation
- [ ] Mouse click to pop a balloon
- [ ] Collision detection
- [ ] Score and missed counter
- [ ] 60-second game timer
- [ ] Pop particle effect
- [ ] Game over screen with restart option

## Planned Improvements
- [ ] Sound effects
- [ ] Special balloons (golden balloon for bonus, bomb balloon for penalty)
- [ ] Difficulty levels
- [ ] High score saving

## Tools & Technologies
- **Language:** Python 3
- **Library:** Pygame
- **Editor:** Visual Studio Code
- **Version Control:** Git and GitHub

## How to Run
> The game code will be added from Week 2.

```bash
pip install pygame
python balloon_pop.py
```

## Project Structure
```
Balloon-Pop-Game/
├── balloon_pop.py   # Main game code (to be added from Week 2)
└── README.md        # Project documentation
```

## Weekly Progress
- **Week 1:** Project setup, README and initial commit
