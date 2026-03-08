import pygame
import time

pygame.init()
pygame.joystick.init()

joy = pygame.joystick.Joystick(0)
joy.init()

print("Controle:", joy.get_name())

print("Vibrando...")

joy.rumble(1.0, 1.0, 2000)

time.sleep(2)

print("Fim")