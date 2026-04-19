import pygame as pg
from random import randrange

window = 1000
fps = 60
time = 0
time_step = 110

tile_size = 50
b_range = (tile_size // 2, window - tile_size // 2, tile_size)

screen = pg.display.set_mode([window] * 2)
clock = pg.time.Clock()
get = lambda: [randrange(*b_range), randrange(*b_range)]

snake = pg.rect.Rect([0, 0, tile_size - 2, tile_size - 2])
snake.center = get()
length = 1
seg = [snake.copy()]
snake_dir = (tile_size, 0)

food = snake.copy()
food.center = get()

while True:
    clock.tick(fps)
    for event in pg.event.get():
        if event.type == pg.QUIT:
            exit()
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_w and snake_dir != (0, tile_size):
                snake_dir = (0, -tile_size)
            if event.key == pg.K_s and snake_dir != (0, -tile_size):
                snake_dir = (0, tile_size)
            if event.key == pg.K_a and snake_dir != (tile_size, 0):
                snake_dir = (-tile_size, 0)
            if event.key == pg.K_d and snake_dir != (-tile_size, 0):
                snake_dir = (tile_size, 0)

    screen.fill((155, 188, 15))
    [pg.draw.rect(screen, (120, 149, 12), segment) for segment in seg]
    pg.draw.rect(screen, (15, 56, 15), food)

    snake_col = pg.Rect.collidelist(snake, seg[:-1]) != -1
    if snake.left < 0 or snake.right > window or snake.top < 0 or snake.bottom > window or snake_col:
        snake.center, food.center = get(), get()
        length, snake_dir = 1, (tile_size, 0)
        seg = [snake.copy()]

    time_now = pg.time.get_ticks()
    if snake.center == food.center:
        food.center = get()
        length += 1

    if time_now - time > time_step:
        time = time_now
        snake.move_ip(snake_dir)
        seg.append(snake.copy())
        seg = seg[-length:]

    pg.display.flip()