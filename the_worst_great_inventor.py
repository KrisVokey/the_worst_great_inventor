"""The Worst Great Inventor -- a text adventure based on the game design manual.

Requires Python 3.8+ and no third-party packages.
"""

# The map never changes. Machinery changes the state of objects within rooms.
ROOMS = {
    "Main Laboratory": {
        "description": (
            "You are standing inside a laboratory filled with strange inventions, "
            "tangled cables, and scattered research notes.\n"
            "A large monitor flashes warnings while an experimental machine "
            "makes an alarming grinding noise.\n"
            "A handwritten notebook sits on the central workbench."
        ),
        "exits": {"north": "Gravity Chamber", "south": "Sound Laboratory",
                  "east": "Duplication Room", "west": "Storage Vault"},
        "items": ["inventor's notebook"],
        "fixtures": ["monitor"],
    },
    "Storage Vault": {
        "description": (
            "You enter a dusty storage room packed with shelves, mysterious "
            "gadgets, and badly labeled equipment.\n"
            'Several boxes are marked "EXTREMELY DANGEROUS -- PROBABLY."\n'
            "On a nearby shelf are magnetic boots, an insulated wrench, "
            "and a voiceprint cylinder."
        ),
        "exits": {"east": "Main Laboratory"},
        "items": ["magnetic boots", "insulated wrench", "voiceprint cylinder"],
        "fixtures": [],
    },
    "Gravity Chamber": {
        "description": (
            "You enter a large chamber where gravity appears to have stopped "
            "obeying the laws of physics.\n"
            "Tools, chairs, and coffee mugs float near the ceiling.\n"
            "A malfunctioning gravity regulator sparks against the far wall.\n"
            "A small prototype key floats beyond your reach."
        ),
        "exits": {"south": "Main Laboratory", "east": "Emergency Control Room"},
        "items": ["prototype key"],
        "fixtures": ["gravity regulator"],
    },
    "Duplication Room": {
        "description": (
            "You enter a room dominated by an enormous duplication machine.\n"
            "It hums violently while manufacturing copies of objects nobody "
            "remembers placing inside it.\n"
            "A small platform sits beneath a scanning device.\n"
            "A red emergency stop button flashes on its control panel."
        ),
        "exits": {"west": "Main Laboratory", "north": "Emergency Control Room"},
        "items": [],
        "fixtures": ["duplication machine", "stop button"],
    },
    "Sound Laboratory": {
        "description": (
            "You enter a laboratory filled with microphones, speakers, "
            "recording equipment, and unusual acoustic machinery.\n"
            "A voice-controlled console emits a continuous, irritating tone.\n"
            'Its display flashes: "VOICE AUTHORIZATION FAILURE."\n'
            "A cylindrical recording slot is visible beside the console."
        ),
        "exits": {"north": "Main Laboratory"},
        "items": [],
        "fixtures": ["voice console", "recording slot"],
    },
    "Emergency Control Room": {
        "description": (
            "You enter a heavily reinforced control room.\n"
            "A massive emergency shutdown lever stands behind a protective barrier.\n"
            "Two identical key slots and a voice authorization reader are "
            "mounted beside it.\n"
            "A large display shows the status of every experimental system."
        ),
        "exits": {"west": "Gravity Chamber", "south": "Duplication Room"},
        "items": [],
        "fixtures": ["status panel", "master lever", "key slots", "authorization reader"],
    },
}

# Names match the manual. Alternative forms are accepted for convenience.
ALIASES = {
    "notebook": "inventor's notebook",
    "inventors notebook": "inventor's notebook",
    "inventor notebook": "inventor's notebook",
    "central warning monitor": "monitor",
    "warning monitor": "monitor",
    "magnetic boot": "magnetic boots",
    "boots": "magnetic boots",
    "wrench": "insulated wrench",
    "cylinder": "voiceprint cylinder",
    "key": "prototype key",
    "original key": "prototype key",
    "original prototype key": "prototype key",
    "duplicator": "duplication machine",
    "duplicator machine": "duplication machine",
    "emergency stop button": "stop button",
    "red emergency stop button": "stop button",
    "voice-control console": "voice console",
    "voice-controlled console": "voice console",
    "voice controlled console": "voice console",
    "voice-controlled security console": "voice console",
    "voice control console": "voice console",
    "security console": "voice console",
    "voice authorization console": "voice console",
    "console": "voice console",
    "token": "authorization token",
    "voice authorization token": "authorization token",
    "emergency status panel": "status panel",
    "system status panel": "status panel",
    "master shutdown lever": "master lever",
    "master emergency shutdown lever": "master lever",
    "emergency shutdown lever": "master lever",
    "shutdown lever": "master lever",
    "lever": "master lever",
    "security key slots": "key slots",
    "voice authorization reader": "authorization reader",
}

ITEM_DESCRIPTIONS = {
    "inventor's notebook": (
        '"Note to self: Connecting three experimental inventions together may '
        'have been unwise.\n\n'
        'The emergency shutdown requires TWO identical prototype keys and a '
        'valid voice authorization token.\n\n'
        'Start with the gravity system. The original prototype key is stored there.\n'
        'Remember to check the Storage Vault for protective equipment.\n\n'
        '-- Dr. Albert Bungle"'
    ),
    "magnetic boots": (
        "A pair of heavy boots with powerful magnetic soles.\n"
        'A warning label reads: "CAUTION: DO NOT USE NEAR REFRIGERATORS, '
        'PACEMAKERS, OR SMALL METALLIC PETS."'
    ),
    "insulated wrench": (
        "An insulated wrench designed for adjusting dangerously unstable "
        "electrical equipment. Its handle is labeled 'MOSTLY SAFE'."
    ),
    "voiceprint cylinder": (
        "A cylindrical recording of Dr. Bungle's voice, marked "
        "'AUTHORIZED VOICE SAMPLE'. It fits the Sound Laboratory console."
    ),
    "prototype key": (
        'A small prototype security key. An inscription reads: '
        '"PROPERTY OF DR. BUNGLE -- DO NOT DUPLICATE."'
    ),
    "duplicate key": "A perfect copy of the prototype key. The two appear identical.",
    "authorization token": (
        'A security token labeled "MASTER SHUTDOWN AUTHORIZATION -- ONE USE ONLY."'
    ),
}

# The flags are all kept together, not scattered across global variables.
INITIAL_FLAGS = {
    "boots_active": False,
    "gravity_repaired": False,
    "key_duplicated": False,
    "duplicator_stopped": False,
    "sonic_repaired": False,
    "original_key_inserted": False,
    "duplicate_key_inserted": False,
    "authorization_complete": False,
    "game_won": False,
    "quit": False,
}

REQUIRED_FOR_SHUTDOWN = (
    "gravity_repaired", "duplicator_stopped", "sonic_repaired",
    "original_key_inserted", "duplicate_key_inserted", "authorization_complete"
)
VALID_DIRECTIONS = ("north", "south", "east", "west")


def new_game():
    """Create independent game data for a new playthrough or automated test."""
    return {
        "room": "Main Laboratory",
        "inventory": [],
        "room_items": {name: list(data["items"]) for name, data in ROOMS.items()},
        "flags": dict(INITIAL_FLAGS),
    }


def normalize_object(name):
    """Treat capitalization, typographic apostrophes, and extra spaces equally."""
    cleaned = " ".join(name.casefold().replace("’", "'").split())
    return ALIASES.get(cleaned, cleaned)


def show_intro():
    return (
        "========================================\n"
        "       THE WORST GREAT INVENTOR\n"
        "========================================\n\n"
        "Welcome to Bungle Laboratories!\n\n"
        "Today is your first day as laboratory assistant to Dr. Albert Bungle.\n"
        "Unfortunately, something has gone wrong.\n\n"
        "WARNING: GRAVITY SYSTEM MALFUNCTION\n"
        "WARNING: DUPLICATION SYSTEM OVERLOAD\n"
        "WARNING: SONIC CONTROL SYSTEM FAILURE\n\n"
        "CRITICAL: EMERGENCY SHUTDOWN REQUIRED!\n\n"
        "Dr. Bungle is nowhere to be found.\n"
        "It appears that saving the laboratory is now your responsibility.\n\n"
        "Type HELP to view available commands."
    )


def show_room(game):
    room_name = game["room"]
    room = ROOMS[room_name]
    description = room["description"]
    if room_name == "Main Laboratory" and not game["room_items"][room_name]:
        description = description.replace(
            "A handwritten notebook sits on the central workbench.",
            "The central workbench is now empty."
        )
    if room_name == "Storage Vault":
        remaining = game["room_items"][room_name]
        if remaining:
            description = description.replace(
                "On a nearby shelf are magnetic boots, an insulated wrench, "
                "and a voiceprint cylinder.",
                "On a nearby shelf you see: " + ", ".join(remaining) + "."
            )
        else:
            description = description.replace(
                "On a nearby shelf are magnetic boots, an insulated wrench, "
                "and a voiceprint cylinder.",
                "The shelf where the useful equipment was stored is empty."
            )
    if room_name == "Gravity Chamber" and game["flags"]["gravity_repaired"]:
        description = (
            "You enter the Gravity Chamber. Its regulator hums steadily, "
            "and the once-floating furniture rests on the floor.\n"
            "The room is safe to cross now."
        )
    if room_name == "Duplication Room" and game["flags"]["duplicator_stopped"]:
        description = (
            "You enter the Duplication Room. The massive duplication machine "
            "is silent, and its emergency stop button is depressed."
        )
    if room_name == "Sound Laboratory" and game["flags"]["sonic_repaired"]:
        description = (
            "You enter the Sound Laboratory. The microphones and speakers "
            "are quiet, and the restored voice console displays READY."
        )
    lines = [f"=== {room_name} ===", description]
    items = game["room_items"][room_name]
    if items:
        lines.append("Objects here: " + ", ".join(items) + ".")
    lines.append("Available exits: " + ", ".join(room["exits"]) + ".")
    return "\n".join(lines)


def move_player(game, direction):
    exits = ROOMS[game["room"]]["exits"]
    if direction not in VALID_DIRECTIONS:
        return "Use GO NORTH, GO SOUTH, GO EAST, or GO WEST."
    if direction not in exits:
        return (f"There is no exit to the {direction}.\n"
                "Available exits: " + ", ".join(exits) + ".")
    game["room"] = exits[direction]
    return f"You travel {direction} into the {game['room']}.\n\n{show_room(game)}"


def status_text(game):
    flags = game["flags"]
    gravity = "STABLE" if flags["gravity_repaired"] else "UNSTABLE"
    duplicate = "SHUT DOWN" if flags["duplicator_stopped"] else "OVERLOADED"
    sonic = "STABLE" if flags["sonic_repaired"] else "UNRESPONSIVE"
    authorized = "COMPLETE" if all(flags[k] for k in (
        "original_key_inserted", "duplicate_key_inserted", "authorization_complete"
    )) else "INCOMPLETE"
    slots = ("KEY ONE ACCEPTED" if flags["original_key_inserted"] else "KEY ONE REQUIRED")
    slots += "; " + ("KEY TWO ACCEPTED" if flags["duplicate_key_inserted"] else "KEY TWO REQUIRED")
    voice = "VOICE AUTHORIZATION VERIFIED" if flags["authorization_complete"] else "VOICE AUTHORIZATION REQUIRED"
    return (
        "EXPERIMENTAL SYSTEM STATUS\n"
        f"GRAVITY: {gravity}\n"
        f"DUPLICATOR: {duplicate}\n"
        f"SONIC SYSTEM: {sonic}\n"
        f"SECURITY AUTHORIZATION: {authorized}\n"
        f"{slots}\n{voice}"
    )


def look_at(game, object_name=""):
    if not object_name:
        return show_room(game)
    obj = normalize_object(object_name)
    room = game["room"]
    flags = game["flags"]

    # Collected items can be examined anywhere; room items only where present.
    if obj in game["inventory"] or obj in game["room_items"][room]:
        if obj == "prototype key" and not flags["gravity_repaired"] and room == "Gravity Chamber":
            return "A prototype key is floating near the ceiling, beyond your reach.\n" + ITEM_DESCRIPTIONS[obj]
        return ITEM_DESCRIPTIONS[obj]

    if obj not in ROOMS[room]["fixtures"]:
        return f"You do not see a {obj} here or in your inventory."

    if obj == "monitor":
        return (
            "Three experimental systems are reporting their status:\n"
            + status_text(game).split("SECURITY AUTHORIZATION:")[0].strip().replace("EXPERIMENTAL SYSTEM STATUS\n", "")
            + "\nEmergency shutdown requires stabilization of all three systems."
        )
    if obj == "gravity regulator":
        return ("The gravity regulator is already functioning normally." if flags["gravity_repaired"]
                else "The regulator is sparking dangerously. You will need stable footing and an insulated tool to repair it.")
    if obj == "duplication machine":
        if flags["duplicator_stopped"]:
            return "The duplication machine has been safely shut down."
        remaining = "0" if flags["key_duplicated"] else "1"
        return ("The machine makes perfect copies of small objects.\n"
                f"AUTHORIZED DUPLICATION CYCLE AVAILABLE: {remaining}\n"
                "Place a prototype key on its platform using USE PROTOTYPE KEY.")
    if obj == "stop button":
        return "A large red emergency stop button. Use it after collecting the duplicate key."
    if obj == "voice console":
        return ("The voice-controlled security console is functioning normally." if flags["sonic_repaired"]
                else 'The voice-controlled security console is malfunctioning.\n"PLEASE PROVIDE AUTHORIZED VOICE SAMPLE."')
    if obj == "recording slot":
        return "A cylindrical slot for Dr. Bungle's voiceprint cylinder."
    if obj == "status panel":
        return status_text(game)
    if obj == "master lever":
        return "A reinforced emergency shutdown lever, protected by two key slots and a voice authorization reader."
    if obj == "key slots":
        return "Two security slots require identical prototype keys.\n" + status_text(game).split("SECURITY AUTHORIZATION:")[1].strip()
    if obj == "authorization reader":
        return "A reader designed to accept a single voice authorization token."
    return "You see nothing unusual."


def take_item(game, object_name):
    obj = normalize_object(object_name)
    if not obj:
        return "What would you like to take? Type TAKE followed by an object name."
    room = game["room"]
    flags = game["flags"]
    if obj in game["inventory"]:
        return f"You have already collected the {obj}."
    if obj in ROOMS[room]["fixtures"]:
        return ("The gravity regulator is permanently attached to the wall." if obj == "gravity regulator"
                else f"The {obj} is permanently installed and cannot be collected.")
    if obj not in game["room_items"][room]:
        if room == "Duplication Room" and obj == "duplicate key" and not flags["key_duplicated"]:
            return "The duplicate key has not been produced yet."
        if room == "Sound Laboratory" and obj == "authorization token" and not flags["sonic_repaired"]:
            return "The console has not produced an authorization token yet."
        return f"You cannot find a {obj} in this room."
    if obj == "prototype key" and not flags["gravity_repaired"]:
        return "The key is floating near the ceiling, well beyond your reach."
    game["room_items"][room].remove(obj)
    game["inventory"].append(obj)
    if obj == "prototype key":
        return ('You collect the prototype key.\nAn inscription reads: '
                '"PROPERTY OF DR. BUNGLE -- DO NOT DUPLICATE."\nThat seems suspiciously specific.')
    if obj == "duplicate key":
        return "You collect the duplicate key. The two keys appear completely identical."
    if obj == "authorization token":
        return ('You collect the authorization token.\nIts label reads: '
                '"MASTER SHUTDOWN AUTHORIZATION -- ONE USE ONLY."')
    return f"You collect the {obj}.\nItem added to inventory."


def use_item(game, object_name):
    obj = normalize_object(object_name)
    if not obj:
        return "What would you like to use? Type USE followed by an object name."
    room = game["room"]
    flags = game["flags"]
    inventory = game["inventory"]

    # A machine or control can be used only in the room where it is installed.
    if obj in ("stop button", "master lever", "gravity regulator", "duplication machine",
               "voice console", "monitor", "status panel", "recording slot", "key slots", "authorization reader"):
        if obj not in ROOMS[room]["fixtures"]:
            return f"There is no {obj} in this room."
        if obj == "stop button":
            if flags["duplicator_stopped"]:
                return "The duplication machine is already shut down."
            if not flags["key_duplicated"] or "duplicate key" in game["room_items"][room]:
                return "Complete the authorized duplication cycle and collect the duplicate key before stopping the machine."
            flags["duplicator_stopped"] = True
            return ("You strike the large red emergency stop button.\n"
                    "The machine produces one final, highly offended beep.\n"
                    "DUPLICATION SYSTEM SHUT DOWN!")
        if obj == "master lever":
            if not shutdown_ready(game):
                return ("EMERGENCY SHUTDOWN DENIED.\n"
                        "All experimental systems must be stabilized and security "
                        "authorization completed before shutdown can begin.\n"
                        "Examine the status panel for details.")
            flags["game_won"] = True
            return end_game()
        if obj == "gravity regulator":
            return "Use the insulated wrench to repair the gravity regulator."
        if obj == "duplication machine":
            return "Place the original key on the platform using USE PROTOTYPE KEY."
        if obj in ("voice console", "recording slot"):
            return "Insert an authorized recording using USE VOICEPRINT CYLINDER."
        return look_at(game, obj)

    if obj not in ITEM_DESCRIPTIONS:
        return f"You do not have a {obj}."
    if obj not in inventory:
        return f"You do not have a {obj}."

    if obj == "inventor's notebook":
        return look_at(game, obj)
    if obj == "magnetic boots":
        if flags["boots_active"]:
            return "You are already wearing the magnetic boots."
        flags["boots_active"] = True
        return ("You put on the magnetic boots.\n"
                "A powerful magnetic field locks your feet securely to the laboratory floor.")
    if obj == "insulated wrench":
        if room != "Gravity Chamber":
            return "There is no gravity regulator here to adjust."
        if flags["gravity_repaired"]:
            return "The gravity regulator is already functioning normally."
        if not flags["boots_active"]:
            return ("The unstable gravity makes it impossible to reach the regulator safely.\n"
                    "You need something to keep your feet on the floor.")
        flags["gravity_repaired"] = True
        return ("You carefully tighten the damaged regulator connections.\n"
                "The chamber shudders. Floating objects begin falling toward the floor.\n"
                "GRAVITY SYSTEM RESTORED!\nThe prototype key falls within reach.")
    if obj == "voiceprint cylinder":
        if room != "Sound Laboratory":
            return "There is no compatible recording device in this room."
        inventory.remove(obj)
        flags["sonic_repaired"] = True
        game["room_items"][room].append("authorization token")
        return ("You insert the cylinder into the recording slot.\n"
                "The speakers crackle. A recorded voice announces:\n"
                '"I, Dr. Albert Bungle, hereby declare this experiment completely safe!"\n'
                "VOICE RECOGNIZED.\nSONIC SYSTEM RESTORED!\n"
                "A small authorization token drops into the collection tray.")
    if obj == "prototype key":
        if room == "Duplication Room":
            if flags["duplicator_stopped"]:
                return "The duplication machine has already been shut down."
            if flags["key_duplicated"]:
                return "The machine has already used its one authorized duplication cycle."
            flags["key_duplicated"] = True
            game["room_items"][room].append("duplicate key")
            return ("You place the prototype key on the duplication platform.\n"
                    "The machine buzzes. A bright flash illuminates the room.\n"
                    "Two identical keys now rest on the platform.\n"
                    "DUPLICATION SUCCESSFUL!\nA duplicate key is available to collect.")
        if room == "Emergency Control Room":
            if not flags["key_duplicated"]:
                return ("Do not insert the original key yet. You still need it "
                        "to create a duplicate in the Duplication Room.")
            inventory.remove(obj)
            flags["original_key_inserted"] = True
            return "You insert the prototype key into the first security slot.\nKEY ONE ACCEPTED."
        return "There is no compatible key slot or duplication platform in this room."
    if obj == "duplicate key":
        if room != "Emergency Control Room":
            return "The duplicate key is needed in the Emergency Control Room."
        inventory.remove(obj)
        flags["duplicate_key_inserted"] = True
        return "You insert the duplicate key into the second security slot.\nKEY TWO ACCEPTED."
    if obj == "authorization token":
        if room != "Emergency Control Room":
            return "The authorization token is needed in the Emergency Control Room."
        inventory.remove(obj)
        flags["authorization_complete"] = True
        if flags["original_key_inserted"] and flags["duplicate_key_inserted"]:
            return ("The console accepts the authorization token.\n"
                    "VOICE AUTHORIZATION VERIFIED.\nEMERGENCY SHUTDOWN UNLOCKED.")
        return ("The console accepts the authorization token.\n"
                "VOICE AUTHORIZATION VERIFIED.\nTwo matching keys are still required.")
    return "Nothing happens."


def show_inventory(game):
    if not game["inventory"]:
        return "Your inventory is empty."
    lines = ["YOUR INVENTORY", "-----------------------"]
    lines.extend(item.title() for item in game["inventory"])
    lines.append(f"\nTotal items: {len(game['inventory'])}")
    return "\n".join(lines)


def show_help():
    return (
        "AVAILABLE COMMANDS\n"
        "go north / go south / go east / go west - Move between rooms\n"
        "look                                - Examine your current room\n"
        "look [object]                       - Examine an item or machine\n"
        "take [object]                       - Collect an object\n"
        "use [object]                        - Use an item or a room control\n"
        "inventory                           - Show your carried items\n"
        "help                                - Display these commands\n"
        "quit                                - Exit the game\n\n"
        "Commands are not case-sensitive; extra spaces are ignored."
    )


def shutdown_ready(game):
    return all(game["flags"][flag] for flag in REQUIRED_FOR_SHUTDOWN)


def check_win(game):
    """Winning requires all six prerequisites AND the final lever action."""
    return game["flags"]["game_won"] and shutdown_ready(game)


def end_game():
    return (
        "You pull the master emergency shutdown lever.\n"
        "The laboratory shakes violently. Warning alarms sound.\n"
        "The experimental reactor begins to power down.\n\n"
        "SYSTEM SHUTDOWN SUCCESSFUL!\nALL CRITICAL SYSTEMS SECURED.\n\n"
        "A hidden compartment opens. Dr. Albert Bungle steps out, holding coffee.\n"
        '"Excellent work!" he announces.\n'
        '"I knew my emergency shutdown system would function perfectly!"\n'
        "You point out that it almost destroyed the laboratory.\n"
        '"Nonsense," he replies. "That was merely an unexpected feature."\n'
        '"Speaking of features, would you like to see my newest invention?"\n'
        "A distant explosion echoes through the laboratory.\n"
        "The screen fades to black.\n\n"
        "CONGRATULATIONS!\n"
        "YOU HAVE SURVIVED YOUR FIRST DAY WORKING FOR THE WORLD'S WORST GREAT INVENTOR!\n"
        "GAME COMPLETED."
    )


def process_command(game, command):
    """Interpret one player command and return the response for display."""
    if game["flags"]["game_won"] or game["flags"]["quit"]:
        return "This game has ended. Start the program again to play."
    command = " ".join(command.casefold().replace("’", "'").split())
    if not command:
        return "Please enter a command. Type HELP to view available commands."
    if command == "help":
        return show_help()
    if command == "inventory":
        return show_inventory(game)
    if command == "quit":
        game["flags"]["quit"] = True
        return ("You have left Bungle Laboratories.\n"
                "The laboratory remains in questionable hands.\nGoodbye.")
    action, _, target = command.partition(" ")
    if action == "go":
        return move_player(game, target)
    if action == "look":
        if target.startswith("at "):
            target = target[3:]
        return look_at(game, target)
    if action == "take":
        return take_item(game, target)
    if action == "use":
        return use_item(game, target)
    return "Unrecognized command.\nType HELP to view available commands."


def main():
    game = new_game()
    print(show_intro())
    print("\n" + show_room(game))
    while not game["flags"]["game_won"] and not game["flags"]["quit"]:
        try:
            command = input("\nWhat would you like to do?\n> ")
        except (EOFError, KeyboardInterrupt):
            print("\nYou have left Bungle Laboratories. Goodbye.")
            break
        print(process_command(game, command))


if __name__ == "__main__":
    main()
