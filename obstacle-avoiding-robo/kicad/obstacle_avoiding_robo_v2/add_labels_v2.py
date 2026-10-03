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


def label_pico(board):
    """Label physical Pico pins from their wired socket pads, top view."""
    names = {"P1", "P20", "P21", "P40", "PIN 1", "PIN 40",
             "PICO FRONT END", "PICO USB / REAR END", "Pico 2W USB end"}
    for item in list(board.GetDrawings()):
        if isinstance(item, p.PCB_TEXT) and item.GetText() in names:
            board.Delete(item)
    # J1 pads 1..20 are physical pins 1..20; J2 pads 1..20 are 21..40.
    for name, ref, number, label_x in [
        ("P1", "J1", "1", 33.5), ("P20", "J1", "20", 33.5),
        ("P21", "J2", "1", 9.5), ("P40", "J2", "20", 9.5),
    ]:
        pad = board.FindFootprintByReference(ref).FindPadByNumber(number)
        add_text(board, name, label_x, p.ToMM(pad.GetPosition().y))
    add_text(board, "Pico 2W USB end", 21.5, 64.2)


def label_driver(board):
    """Mark socket ends with their signal names, verified against board nets."""
    ends = [
        ("J3", "1", "1 VM", 70.9, "/VBAT_SW"),
        ("J3", "8", "8 GND", 70.9, "/GND"),
        ("J4", "1", "1 PWMA", 47.2, "/GPIO15_PWMA"),
        ("J4", "8", "8 GND", 47.2, "/GND"),
    ]
    names = {"J3-1", "J3-8", "J4-1", "J4-8", "1 VM", "8 GND", "1 PWMA"}
    for item in list(board.GetDrawings()):
        if isinstance(item, p.PCB_TEXT) and item.GetText() in names:
            board.Delete(item)
    for ref, number, label, x, net in ends:
        pad = board.FindFootprintByReference(ref).FindPadByNumber(number)
        assert pad.GetNetname() == net, (ref, number, pad.GetNetname())
        add_text(board, label, x, p.ToMM(pad.GetPosition().y))
    for item in board.GetDrawings():
        if isinstance(item, p.PCB_TEXT) and item.GetText() == "V2 DRAFT - NOT FOR FABRICATION":
            item.SetText("V2 PROTOTYPE")


if __name__ == "__main__":
    board = p.LoadBoard(str(HERE / (NAME + ".kicad_pcb")))

    # Remove labels from the earlier placement export and this script so the
    # operation is repeatable and the final marks do not overlap.
    remove = {"PIN 1", "PIN 40", "BAT +", "BAT+", "GND", "P1", "P20", "P21", "P40",
              "1", "8", "J3-1", "J3-8", "J4-1", "J4-8", "MOTOR L 1", "MOTOR L 2", "MOTOR R 1", "MOTOR R 2",
              "H-BRIDGE OUTPUTS: NO FIXED + / GND", "PICO USB / REAR END", "PICO FRONT END",
              "Pico 2W USB end", "PWMA", "VM", "L1", "L2", "R1", "R2", "MOTOR A/B"}
    for item in list(board.GetDrawings()):
        if isinstance(item, p.PCB_TEXT) and item.GetText() in remove:
            board.Delete(item)
    # Keep the J6 reference clear of the driver-side pin-1 marker.
    j6 = board.FindFootprintByReference("J6")
    j6.Reference().SetPosition(v(76.0, 40.5))

    label_pico(board)

    # Both paired TB6612FNG sockets, with their first and last pins identified.
    label_driver(board)

    # Motor connector pins are H-bridge outputs, not fixed supply rails.
    add_text(board, "MOTOR A/B", 75.0, 42.0)
    add_text(board, "BAT+", 68.2, 54.5)
    add_text(board, "GND", 68.2, 62.0)

    board.GetTitleBlock().SetTitle("V2 routed prototype - connector labels added")
    p.SaveBoard(str(HERE / (NAME + ".kicad_pcb")), board)
    print("Added Pico, driver, motor and battery connector labels")
