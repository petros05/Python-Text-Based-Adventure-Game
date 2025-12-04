# Mansion Adventure

A text-based adventure game where you explore an abandoned mansion, solve puzzles, and discover hidden treasures. This is a final school project.

## Game Overview

Mansion Adventure is an interactive console-based game that challenges players to navigate through multiple rooms, collect items, and solve puzzles to reach the treasure room. Explore freely, manage your inventory, and uncover the secrets of the mysterious mansion.

## Features

- **6+ Interconnected Rooms**: Navigate through the Entrance Hall, Library, Kitchen, Dining Room, Hallway, and Attic
- **Inventory System**: Collect and manage items as you explore
- **Puzzle Solving**: Use items strategically to unlock doors and progress
- **Free Movement**: Move between connected rooms in any order
- **Console-Based Gameplay**: Simple text-based interface with color-coded output

## How to Play

### Starting the Game

Run the game with:
```bash
python main.py
```

### Basic Commands

In each room, you can use the following commands:

- **look** - Examine your surroundings for clues and details
- **take key** - Pick up items (e.g., `take key`)
- **use coin** - Use items to solve puzzles (e.g., `use coin`)
- **north/south/east/west** - Move to connected rooms
- **inventory** - Check what items you're carrying

### Game Objective

1. Explore the mansion and find the **golden key**
2. Use the key to open the **locked chest** in the Library to obtain a **golden coin**
3. Use the golden coin to unlock the door in the Dining Room
4. Reach the **Treasure Room** to win the game

## Room Guide

| Room | Connections | Items/Puzzle |
|------|-------------|--------------|
| **Entrance Hall** | North → Library, East → Kitchen | Key available |
| **Library** | South → Entrance, East → Hallway | Locked chest (requires key) |
| **Kitchen** | West → Entrance, North → Dining Room | None |
| **Dining Room** | South → Kitchen, North → Treasure Room | Golden slot (requires coin) |
| **Hallway** | West → Library, North → Attic | None |
| **Attic** | South → Hallway | None |
| **Treasure Room** | Final destination | Victory! |

## Example Walkthrough (To win the game): 

```
take key           - Pick up the key from the entrance
north              - Go to the library
open chest         - Unlock the chest with the key and get the coin
south              - Return to entrance
east               - Go to kitchen
north              - Go to dining room
use coin           - Insert the coin and unlock the northern door
```

## Requirements

- Python 3.x

## Installation

No external dependencies required. Simply clone or download the project files and run:
```bash
python main.py
```

## Technical Details

- **Language**: Python 3
- **Type**: Console-based text adventure
- **Architecture**: Room-based system with global inventory management
- **Features**: ANSI color support for enhanced console output

## Notes

- The game uses ANSI color codes for visual enhancement. If colors don't display properly, the game will still function correctly
- All gameplay is text-based with no graphics
- Use `inventory` command at any time to check your items

