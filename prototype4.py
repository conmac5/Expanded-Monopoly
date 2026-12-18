#This prototype will be the wins screen that pops up after a user wins or loses a match in any gamemode. 
"""Run the previous prototypes and show the result of each completed game."""

import pygame

import prototype1
import prototype2
import prototype3


def show_result_screen(game_won):
    """Display the match result until the player continues."""
    screen = pygame.display.get_surface()
    width, height = screen.get_size()
    background = (30, 30, 30)
    text_colour = (80, 255, 80) if game_won else (255, 80, 80)
    title = "YOU WIN!" if game_won else "YOU LOSE!"
    title_font = pygame.font.SysFont("arialblack", 72)
    instruction_font = pygame.font.SysFont("Arial", 28)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                prototype2.run = False
                running = False
            elif event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                running = False

        screen.fill(background)
        title_image = title_font.render(title, True, text_colour)
        screen.blit(title_image, title_image.get_rect(center=(width // 2, height // 2 - 35)))
        instruction = instruction_font.render(
            "Click or press any key to return to the menu",
            True,
            (240, 240, 240),
        )
        screen.blit(instruction, instruction.get_rect(center=(width // 2, height // 2 + 55)))
        pygame.display.flip()
        prototype2.clock.tick(60)


def main():
    prototype2.main(on_game_end=show_result_screen)


if __name__ == "__main__":
    main()
    pygame.quit()
