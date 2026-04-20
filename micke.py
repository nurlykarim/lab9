import pygame
import datetime

pygame.init()
W, H = 800, 800
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Часы Микки Мауса")
clock = pygame.time.Clock()

# 1. ЗАГРУЗКА
# Добавляем .convert_alpha(), чтобы прозрачность работала четко
main_clock = pygame.image.load('image/main_clock.png').convert_alpha()
hand_right_orig = pygame.image.load('image/right_hand.png').convert_alpha()
hand_left_orig = pygame.image.load('image/left_hand.png').convert_alpha()

# 2. ПОДГОНКА РАЗМЕРОВ РУК (чтобы не были на весь экран)
# Делаем руки тонкими и нужной длины
hand_right = pygame.transform.scale(hand_right_orig, (40, 280)) # Минутная
hand_left = pygame.transform.scale(hand_left_orig, (25, 200))   # Секундная

def rotate_hand(surface, angle):
    rotated_surface = pygame.transform.rotate(surface, -angle)
    # СТАВИМ ЦЕНТР ВРАЩЕНИЯ СТРЕЛОК В (400, 400)
    rect = rotated_surface.get_rect(center=(400, 400))
    return rotated_surface, rect

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Получаем время
    now = datetime.datetime.now()
    sec_angle = now.second * 6 - 180
    min_angle = now.minute * 6 - 180

    screen.fill((255, 255, 255)) # Чистый белый фон

    # === САМОЕ ВАЖНОЕ ТУТ ===
    # Создаем рамку для циферблата и ГОВОРИМ ЕЙ БЫТЬ В ЦЕНТРЕ (400, 400)
    # Теперь циферблат не улетит в угол!
    main_rect = main_clock.get_rect(center=(400, 400))
    screen.blit(main_clock, main_rect) 

    # Отрисовка стрелок (они тоже центрированы в 400, 400)
    surf_min, rect_min = rotate_hand(hand_right, min_angle)
    surf_sec, rect_sec = rotate_hand(hand_left, sec_angle)

    screen.blit(surf_min, rect_min)
    screen.blit(surf_sec, rect_sec)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()