import pygame
import os

pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Music Player")

songs = ['music/track1.mp3', 'music/track2.mp3', 'music/track3.mp3']
current_track = 0

if not os.path.exists(songs[current_track]):
    songs = ['music/track1.mp3', 'music/track2.mp3', 'music/track3.mp3']

pygame.mixer.music.load(songs[current_track])

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p: # PLAY
                pygame.mixer.music.play()
            elif event.key == pygame.K_s: # STOP
                pygame.mixer.music.stop()
            elif event.key == pygame.K_n: # NEXT
                current_track = (current_track + 1) % len(songs)
                pygame.mixer.music.load(songs[current_track])
                pygame.mixer.music.play()
            elif event.key == pygame.K_b: # BACK
                current_track = (current_track - 1) % len(songs)
                pygame.mixer.music.load(songs[current_track])
                pygame.mixer.music.play()

    screen.fill((30, 30, 30))
    pygame.display.flip()

pygame.quit()