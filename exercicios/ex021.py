import pygame

pygame.init()

# Inicializa o mixer com configurações padrão
pygame.mixer.init()

# Carrega e toca a música
pygame.mixer.music.load('friend.mp3')
pygame.mixer.music.play()

# Aguarda a música terminar
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
