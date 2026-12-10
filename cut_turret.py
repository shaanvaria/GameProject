import os
import pygame

# Run this ONCE. It cuts "Turret Bot.png" into 12 separate pictures and saves them in Unit3.
# The black background is made see-through, so only the turret shows in the game.
# Turret Bot, CC0, https://opengameart.org/node/83330

FOLDER = os.path.dirname(os.path.abspath(__file__))     # the Unit3 folder
sheet = pygame.image.load(os.path.join(FOLDER, "Turret Bot.png"))

# The sheet is 64 x 96: 4 frames across, 3 rows down, so each frame is 16 x 32
for row in range(3):
    for col in range(4):
        frame = pygame.Surface((16, 32), pygame.SRCALPHA)     # starts fully see-through
        for x in range(16):
            for y in range(32):
                color = sheet.get_at((col * 16 + x, row * 32 + y))
                if color[0] != 0 or color[1] != 0 or color[2] != 0:   # skip black pixels
                    frame.set_at((x, y), color)
        frame = pygame.transform.scale(frame, (64, 128))      # 4 times bigger
        filename = "turret_" + str(row) + "_" + str(col) + ".png"     # e.g. turret_1_2.png
        pygame.image.save(frame, os.path.join(FOLDER, filename))
        print("saved", filename)
