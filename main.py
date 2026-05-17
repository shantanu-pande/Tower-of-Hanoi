#!/usr/bin/env python3
# Tower of Hanoi - simple ASCII demo

import os
import time

NUM_DISKS = 4
DELAY     = 0.6

pegs = {"A": [], "B": [], "C": []}
moves = 0

def init():
    global moves
    pegs["A"] = list(range(NUM_DISKS, 0, -1))
    pegs["B"] = []
    pegs["C"] = []
    moves = 0

def draw():
    os.system("clear" if os.name == "posix" else "cls")
    print(f"\n  TOWER OF HANOI   |   Disks: {NUM_DISKS}   Moves: {moves}\n")
    for row in range(NUM_DISKS - 1, -1, -1):
        line = ""
        for peg in ("A", "B", "C"):
            stack = pegs[peg]
            val = stack[row] if row < len(stack) else 0
            disk = ("=" * val) + "|" + ("=" * val) if val else "|"
            line += f"{disk:^{NUM_DISKS*2+3}}  "
        print(line)
    sep = "-" * (NUM_DISKS * 2 + 1)
    print(f"  {sep}    {sep}    {sep}")
    print(f"  {'A':^{NUM_DISKS*2+1}}    {'B':^{NUM_DISKS*2+1}}    {'C':^{NUM_DISKS*2+1}}\n")

def move(src, dst):
    global moves
    disk = pegs[src].pop()
    pegs[dst].append(disk)
    moves += 1
    draw()
    print(f"  Move {moves}: Disk {disk}  {src} -> {dst}\n")
    time.sleep(DELAY)

def hanoi(n, src, aux, dst):
    if n == 0:
        return
    hanoi(n - 1, src, dst, aux)
    move(src, dst)
    hanoi(n - 1, aux, src, dst)

init()
draw()
time.sleep(1)
hanoi(NUM_DISKS, "A", "B", "C")
print(f"  Solved in {moves} moves (optimal = {2**NUM_DISKS - 1})\n")
