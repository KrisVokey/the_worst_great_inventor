# The Worst Great Inventor

A single-player, text-based science-fiction comedy/puzzle adventure created in Python. You are the new laboratory assistant to **Dr. Albert Bungle**. On your first day, his interconnected gravity, duplication, and sound-control inventions are malfunctioning. Repair the systems, satisfy the laboratory's security controls, and activate the emergency shutdown to save the building.

## Requirements and launch

- Python 3.8 or later. No external packages or libraries are required.
- Keep `the_worst_great_inventor.py` in your project folder.
- Open a terminal in that folder and run:

```bash
python the_worst_great_inventor.py
```

On some operating systems the command is `python3 the_worst_great_inventor.py`.

## Commands

| Command | Purpose |
| --- | --- |
| `go north`, `go south`, `go east`, `go west` | Move to an adjacent room, if an exit exists. |
| `look` | Describe the current room, objects, and exits. |
| `look [object]` | Examine an object or installed machine. |
| `take [object]` | Pick up a collectible object. |
| `use [object]` | Use an item from inventory or a fixed room control. |
| `inventory` | List the objects you are carrying. |
| `help` | Display the command reference. |
| `quit` | Exit without winning. |

Commands ignore capitalization and extra spaces. Several alternative object names are recognized (for example, `notebook`, `boots`, `wrench`, `stop button`, and `voice console`).

## How the game works

Explore **six fixed, connected rooms** using compass directions. Examine objects for clues, collect useful equipment, and solve **three main puzzles** involving gravity stabilization, a duplicator, and voice authorization. Collected items disappear from their rooms. Reusable tools stay in inventory; inserted or consumed objects are removed after use.

To win, stabilize the three experimental systems, obtain the required security items, use them at the emergency control panel, and pull the master shutdown lever. The notebook in the starting room provides clues. There is no timer, combat, death, save system, or inventory size limit. Failed commands do not permanently prevent completion.

## Automated testing

The separate `test_the_worst_great_inventor.py` file uses Python's standard `unittest` library. Keep it beside the game file, then run:

```bash
python -m unittest -v test_the_worst_great_inventor.py
```

Tests cover the complete winning walkthrough, six-room navigation, inventory and item examination, command aliases, invalid commands, puzzle prerequisites, repeat attempts, alternate puzzle order, and protection against unwinnable states.

## Known limitations

The game is text-only, single-player, and has one intended winning ending. Progress is held in memory; exiting ends the current playthrough. The directional room map remains fixed during the game.
