import main
import public_vars
import pygame

def LEVEL():
    """Creates and draws level tiles."""
    tile_colour = (225, 0, 0)
    for i in range(public_vars.height // public_vars.tile_size):
        for j in range(public_vars.width // public_vars.tile_size):
            tile = pygame.Rect(j * public_vars.tile_size, i * public_vars.tile_size, public_vars.tile_size, public_vars.tile_size)
            pygame.draw.rect(public_vars.screen, tile_colour, tile)
