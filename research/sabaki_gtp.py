"""Bridge Sabaki's GTP v2 session to the original selected Skill19 player."""

import argparse
from pathlib import Path
import sys


GO = Path(__file__).resolve().parents[1] / "go"
sys.path.insert(0, str(GO))

from gtp import Gtp
from referee import Board, KOMI, action


COMMANDS = (
    "protocol_version", "name", "version", "known_command", "list_commands",
    "boardsize", "clear_board", "komi", "play", "genmove", "final_score", "quit",
)
ARG_COUNTS = {"boardsize": 1, "komi": 1, "play": 2, "genmove": 1, "known_command": 1}


def respond(success, command_id, message=""):
    prefix = "=" if success else "?"
    separator = " " if message else ""
    print(f"{prefix}{command_id}{separator}{message}\n", flush=True)


def serve(engine):
    board = Board()
    for line in sys.stdin:
        fields = line.split("#", 1)[0].split()
        if not fields:
            continue
        command_id = fields.pop(0) if fields[0].isdecimal() else ""
        if not fields or fields[0] not in COMMANDS:
            respond(False, command_id, "unknown command")
            continue
        command, *args = fields
        if len(args) != ARG_COUNTS.get(command, 0):
            respond(False, command_id, "wrong number of arguments")
            continue
        try:
            if command == "protocol_version":
                result = "2"
            elif command == "list_commands":
                result = "\n".join(COMMANDS)
            elif command == "known_command":
                result = "true" if args[0] in COMMANDS else "false"
            elif command in {"boardsize", "clear_board"}:
                if args and args[0] != "19":
                    raise ValueError("Skill19 requires a 19x19 board")
                result = engine.ask(" ".join([command, *args]))
                board = Board()
            elif command == "komi":
                if float(args[0]) != KOMI:
                    raise ValueError("Skill19 requires 7.5 komi")
                result = engine.ask("komi 7.5")
            elif command in {"play", "genmove"}:
                color = {"b": "B", "black": "B", "w": "W", "white": "W"}.get(args[0].lower())
                if color != "BW"[board.ply % 2]:
                    raise ValueError("unexpected color")
                if command == "play":
                    vertex = args[1].upper()
                    board.play(action(vertex))
                    result = engine.ask(f"play {color} {vertex}")
                else:
                    if board.passes == 2:
                        raise ValueError("game is over")
                    result = engine.ask(f"genmove {color}")
                    board.play(action(result))
            else:
                result = engine.ask(command)
        except ValueError as error:
            respond(False, command_id, str(error))
            continue
        except (OSError, RuntimeError) as error:
            respond(False, command_id, str(error))
            return
        respond(True, command_id, result)
        if command == "quit":
            return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--visits", type=int, default=256)
    args = parser.parse_args()
    selected = GO / "6.3" / "selected"
    engine = Gtp([
        selected / "player", "--policy", selected / "policy.bin",
        "--seed", str(args.seed), "--visits", str(args.visits),
    ])
    try:
        serve(engine)
    finally:
        engine.close()


if __name__ == "__main__":
    main()
