
import math
import pygame
import cv2
import numpy as np
import os
import sys

# =================================
# SCREEN SETTINGS
# =================================
WIDTH = 900
HEIGHT = 700
FPS = 60

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flower Animation")

clock = pygame.time.Clock()

BG = (0, 0, 0)

VIDEO_FILE = "Flower_Animation.mp4"

# =================================
# VIDEO RECORDING
# =================================
fourcc = cv2.VideoWriter_fourcc(*"mp4v")

video = cv2.VideoWriter(
    VIDEO_FILE,
    fourcc,
    FPS,
    (WIDTH, HEIGHT)
)

if not video.isOpened():
    raise RuntimeError("Video recording could not start!")

print("Recording Started!", flush=True)

# =================================
# CANVAS
# =================================
canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill(BG)

colors = [
    (255, 0, 0),
    (255, 105, 180),
    (128, 0, 128),
    (0, 0, 255)
]

# =================================
# FLOWER SETTINGS
# =================================
center_x = WIDTH // 2
center_y = HEIGHT // 2

radius = 100

TOTAL = 100

# Circle smoothness
CIRCLE_SEGMENTS = 360

# Drawing speed
POINTS_PER_FRAME = 90

iteration = 0
segment = 0
heading = 0

# =================================
# CIRCLE POINT FUNCTION
# =================================
def get_point(angle, heading):

    h = math.radians(heading)

    cx = center_x - radius * math.sin(h)
    cy = center_y - radius * math.cos(h)

    x = cx + radius * math.sin(h + angle)
    y = cy + radius * math.cos(h + angle)

    return int(x), int(y)


# =================================
# MAIN LOOP
# =================================
running = True
completed = False
hold_frames = 0

try:

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

        # =================================
        # DRAW FLOWER GRADUALLY
        # =================================
        if not completed:

            points_drawn = 0

            while (
                iteration < TOTAL
                and points_drawn < POINTS_PER_FRAME
            ):

                color = colors[iteration % len(colors)]

                previous_angle = (
                    (segment - 1) / CIRCLE_SEGMENTS
                ) * math.tau

                current_angle = (
                    segment / CIRCLE_SEGMENTS
                ) * math.tau

                p1 = get_point(previous_angle, heading)
                p2 = get_point(current_angle, heading)

                pygame.draw.aaline(
                    canvas,
                    color,
                    p1,
                    p2
                )

                segment += 1
                points_drawn += 1

                # Circle completed
                if segment > CIRCLE_SEGMENTS:

                    segment = 0
                    iteration += 1

                    # Turtle left(91)
                    heading += 91

            # Flower completed
            if iteration >= TOTAL:

                completed = True

                print("Flower Completed!", flush=True)

        # =================================
        # DISPLAY
        # =================================
        screen.fill(BG)
        screen.blit(canvas, (0, 0))

        # =================================
        # COMPLETION MESSAGE
        # =================================
        if completed:

            hold_frames += 1

            font = pygame.font.SysFont(
                "Arial",
                25,
                bold=True
            )

            message = font.render(
                "Beautiful Flower!",
                True,
                (255, 215, 0)
            )

            screen.blit(
                message,
                (
                    WIDTH // 2 - message.get_width() // 2,
                    640
                )
            )

        pygame.display.flip()

        # =================================
        # RECORD PYGAME FRAME
        # =================================
        frame = pygame.surfarray.array3d(screen)

        frame = frame.transpose((1, 0, 2))

        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_RGB2BGR
        )

        video.write(frame)

        # =================================
        # STOP AFTER 3 SECONDS
        # =================================
        if completed and hold_frames >= FPS * 3:

            running = False

        clock.tick(FPS)

finally:

    if video.isOpened():
        video.release()

    pygame.quit()

if completed:

    print("Video Saved Successfully!", flush=True)
    print(os.path.abspath(VIDEO_FILE), flush=True)

sys.exit()
