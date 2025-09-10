import pygame
import main
import public_vars
from obj import BOX, DOOR

def Level_load(data, size_x, size_y):
    """Creates and stores wall objects for collision."""
    global walls
    walls.clear()
    
    for row_index, row in enumerate(data):
        for col_index, tile in enumerate(row):
            if tile == 1:  # Process walls only
                wall_rect = pygame.Rect(col_index * size_x, row_index * size_y, size_x, size_y)
                walls.append(wall_rect)
            
            if tile == 2:
                BOX(col_index * size_x, row_index * size_y, size_x / 2 , size_y / 2, 4)
            
            if tile == 3:
                DOOR(col_index * size_x, row_index * size_y, size_x, size_y / 2, 4)


    for wall in walls:
        pygame.draw.rect(main.screen, public_vars.WALL_COLOUR, wall)
