import pygame
import random
import sys
import cv2
import os

# =================================
# GANPATI SQUARE ANIMATION
# BLACK BACKGROUND + VIDEO RECORDING
# =================================

pygame.init()

WIDTH = 700
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ganpati Bappa Animation")

clock = pygame.time.Clock()

# BLACK BACKGROUND
BG = (0, 0, 0)

IMAGE_FILE = "ganpati.png"
VIDEO_FILE = "Ganpati_Animation.mp4"

SQUARE_SIZE = 5
IMAGE_SIZE = 560

FPS = 60

# =================================
# VIDEO RECORDING SETUP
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

print("Video Recording Started!")

# =================================
# LOAD IMAGE
# =================================

img = pygame.image.load(IMAGE_FILE)

img = pygame.transform.smoothscale(
    img, (IMAGE_SIZE, IMAGE_SIZE)
)

# =================================
# CREATE SQUARES
# =================================

squares = []

random.seed(10)

for y in range(0, IMAGE_SIZE, SQUARE_SIZE):

    for x in range(0, IMAGE_SIZE, SQUARE_SIZE):

        color = img.get_at((
            x + SQUARE_SIZE // 2,
            y + SQUARE_SIZE // 2
        ))

        squares.append({
            "x": x,
            "y": y,
            "color": color,
            "current_x": random.randint(0, WIDTH),
            "current_y": random.randint(0, HEIGHT),
            "visible": False
        })

random.shuffle(squares)

# =================================
# ANIMATION SETTINGS
# =================================

index = 0
counter = 0

BUILD_SPEED = 1
SQUARES_PER_FRAME = 40

running = True
completed = False

hold_frames = 0
recording = True

# =================================
# MAIN LOOP
# =================================

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # BLACK BACKGROUND
    screen.fill(BG)

    # BUILD GANPATI
    if not completed:

        counter += 1

        if counter >= BUILD_SPEED:

            counter = 0

            for _ in range(SQUARES_PER_FRAME):

                if index < len(squares):

                    squares[index]["visible"] = True
                    index += 1

                else:
                    completed = True
                    print("Ganpati Completed!")
                    break

    # DRAW SQUARES
    for square in squares:

        if square["visible"]:

            target_x = square["x"] + 70
            target_y = square["y"] + 70

            square["current_x"] += (
                target_x - square["current_x"]
            ) * 0.15

            square["current_y"] += (
                target_y - square["current_y"]
            ) * 0.15

            pygame.draw.rect(
                screen,
                square["color"],
                (
                    int(square["current_x"]),
                    int(square["current_y"]),
                    SQUARE_SIZE,
                    SQUARE_SIZE
                )
            )

    # COMPLETION MESSAGE
    if completed:

        font = pygame.font.SysFont(
            "Arial", 25, bold=True
        )

        message = font.render(
            "Ganpati Bappa Morya!",
            True,
            (255, 215, 0)
        )

        screen.blit(
            message,
            (
                WIDTH // 2 - message.get_width() // 2,
                650
            )
        )

        hold_frames += 1

    # UPDATE SCREEN
    pygame.display.flip()

    # =================================
    # RECORD PYGAME WINDOW
    # =================================

    if recording:

        frame = pygame.surfarray.array3d(screen)

        frame = frame.transpose((1, 0, 2))

        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_RGB2BGR
        )

        video.write(frame)

    # STOP RECORDING AFTER 3 SECONDS
    if completed and hold_frames >= FPS * 3:

        if recording:

            video.release()
            recording = False

            print("Video Saved Successfully!")
            print(os.path.abspath(VIDEO_FILE))

    clock.tick(FPS)

# =================================
# CLOSE AND SAVE
# =================================

if recording:
    video.release()

pygame.quit()
sys.exit()
