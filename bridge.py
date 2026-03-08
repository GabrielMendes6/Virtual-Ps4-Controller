import pygame
import vgamepad as vg
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("Nenhum controle detectado")
    quit()

joy = pygame.joystick.Joystick(0)
joy.init()

print("Controle detectado:", joy.get_name())

gamepad = vg.VDS4Gamepad()

deadzone = 0.05
last_rumble = 0


def apply_deadzone(v):
    if abs(v) < deadzone:
        return 0
    return v


def convert_axis(v):
    return int((v + 1) * 127.5)


clock = pygame.time.Clock()

while True:

    pygame.event.pump()

    # =========================
    # ANALÓGICOS
    # =========================

    lx = convert_axis(apply_deadzone(joy.get_axis(0)))
    ly = convert_axis(apply_deadzone(joy.get_axis(1)))

    rx = convert_axis(apply_deadzone(joy.get_axis(2)))
    ry = convert_axis(apply_deadzone(joy.get_axis(3)))

    gamepad.left_joystick(x_value=lx, y_value=ly)
    gamepad.right_joystick(x_value=rx, y_value=ry)

    # =========================
    # TRIGGERS
    # =========================

    lt = joy.get_axis(4)
    rt = joy.get_axis(5)

    lt = int((lt + 1) * 127.5)
    rt = int((rt + 1) * 127.5)

    gamepad.left_trigger(value=lt)
    gamepad.right_trigger(value=rt)

    # =========================
    # BOTÕES
    # =========================

    if joy.get_button(0):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_CROSS)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_CROSS)

    if joy.get_button(1):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_CIRCLE)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_CIRCLE)

    if joy.get_button(2):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_SQUARE)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_SQUARE)

    if joy.get_button(3):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_TRIANGLE)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_TRIANGLE)

    # LB / RB

    if joy.get_button(4):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_SHOULDER_LEFT)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_SHOULDER_LEFT)

    if joy.get_button(5):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_SHOULDER_RIGHT)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_SHOULDER_RIGHT)

    # BACK

    if joy.get_button(6):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_SHARE)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_SHARE)

    # START

    if joy.get_button(7):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_OPTIONS)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_OPTIONS)

    # L3 / R3

    if joy.get_button(8):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_THUMB_LEFT)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_THUMB_LEFT)

    if joy.get_button(9):
        gamepad.press_button(vg.DS4_BUTTONS.DS4_BUTTON_THUMB_RIGHT)
    else:
        gamepad.release_button(vg.DS4_BUTTONS.DS4_BUTTON_THUMB_RIGHT)

    # =========================
    # D-PAD
    # =========================

    hat = joy.get_hat(0)

    if hat == (0, 1):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NORTH)

    elif hat == (0, -1):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_SOUTH)

    elif hat == (1, 0):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_EAST)

    elif hat == (-1, 0):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_WEST)

    elif hat == (1, 1):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NORTHEAST)

    elif hat == (-1, 1):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NORTHWEST)

    elif hat == (1, -1):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_SOUTHEAST)

    elif hat == (-1, -1):
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_SOUTHWEST)

    else:
        gamepad.directional_pad(vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NONE)

    # =========================
    # ATUALIZA CONTROLE
    # =========================

    gamepad.update()

    # =========================
    # VIBRAÇÃO
    # =========================

    try:

        rumble = gamepad.get_vibration()

        if rumble and time.time() - last_rumble > 0.05:

            left = rumble.large_motor / 255
            right = rumble.small_motor / 255

            joy.rumble(left, right, 50)

            last_rumble = time.time()
        
        if lt > 200 or rt > 200:
            joy.rumble(1, 1, 40)

    except:
        pass

    clock.tick(250)