import os
import pygame

# Run this ONCE. It cuts player.png into 16 separate pictures and saves them in Unit3.

FOLDER = os.path.dirname(os.path.abspath(__file__))     # the Unit3 folder
sheet = pygame.image.load(os.path.join(FOLDER, "player.png"))

directions = ["down", "left", "right", "up"]     # row 0, 1, 2, 3 of the sheet

for row in range(4):
    for col in range(4):
        frame = sheet.subsurface((col * 32, row * 64, 32, 64))
        frame = pygame.transform.scale(frame, (64, 128))
        filename = directions[row] + "_" + str(col) + ".png"     # e.g. left_2.png
        pygame.image.save(frame, os.path.join(FOLDER, filename))
        print("saved", filename)