#!/usr/bin/env python3
"""Add connector orientation labels to the routed v2 review board."""
from pathlib import Path
import pcbnew as p

HERE = Path(__file__).resolve().parent
NAME = "obstacle_avoiding_robo_v2"


def v(x, y):
    return p.VECTOR2I(p.FromMM(x), p.FromMM(y))


def add_text(board, value, x, y, size=0.75):
    text = p.PCB_TEXT(board)
    text.SetText(value)
    text.SetPosition(v(x, y))
    text.SetLayer(p.F_SilkS)
    text.SetTextSize(v(max(size, 0.8), max(size, 0.8)))
    text.SetTextThickness(p.FromMM(0.12))
    board.Add(text)


if __name__ == "__main__":
    board = p.LoadBoard(str(HERE / (NAME + ".kicad_pcb")))

    # Remove labels from the earlier placement export and this script so the
    # operation is repeatable and the final marks do not overlap.
    remove = {"PIN 1", "PIN 40", "BAT +", "BAT+", "GND", "P1", "P20", "P21", "P40",
              "1", "8", "J3-1", "J3-8", "J4-1", "J4-8", "MOTOR L 1", "MOTOR L 2", "MOTOR R 1", "MOTOR R 2",
              "H-BRIDGE OUTPUTS: NO FIXED + / GND", "PICO USB / REAR END", "PICO FRONT END",
              "PWMA", "VM"}
    for item in list(board.GetDrawings()):
        if isinstance(item, p.PCB_TEXT) and item.GetText() in remove:
            board.Delete(item)
    # Keep the J6 reference clear of the driver-side pin-1 marker.
    j6 = board.FindFootprintByReference("J6")
    j6.Reference().SetPosition(v(72.0, 42.0))

    # Pico socket endpoints: J2 pin 1/20 and J1 pin 21/40.
    add_text(board, "P20", 6.5, 14.87)
    add_text(board, "P1", 7.0, 63.13)
    add_text(board, "P21", 35.8, 14.87)
    add_text(board, "P40", 35.8, 63.13)
    add_text(board, "PICO FRONT END", 21.5, 11.0)
    add_text(board, "PICO USB / REAR END", 21.5, 64.2)

    # Both paired TB6612FNG sockets, with their first and last pins identified.
    add_text(board, "J3-1", 72.0, 37.78)
    add_text(board, "J3-8", 72.0, 20.0)
    add_text(board, "J4-1", 43.0, 37.78)
    add_text(board, "J4-8", 43.0, 20.0)

    # Motor connector pins are H-bridge outputs, not fixed supply rails.
    add_text(board, "L1", 70.0, 24.8)
    add_text(board, "L2", 70.0, 29.8)
    add_text(board, "R1", 70.0, 34.8)
    add_text(board, "R2", 70.0, 39.8)
    add_text(board, "MOTOR A/B", 69.5, 43.0)
    add_text(board, "BAT+", 68.2, 54.5)
    add_text(board, "GND", 68.2, 62.0)

    board.GetTitleBlock().SetTitle("V2 routed prototype - connector labels added")
    p.SaveBoard(str(HERE / (NAME + ".kicad_pcb")), board)
    print("Added Pico, driver, motor and battery connector labels")
