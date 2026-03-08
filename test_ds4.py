import vgamepad as vg
import time

gamepad = vg.VDS4Gamepad()

print("pressionando X")

gamepad.press_button(button=vg.DS4_BUTTONS.DS4_BUTTON_CROSS)
gamepad.update()

time.sleep(1)

gamepad.release_button(button=vg.DS4_BUTTONS.DS4_BUTTON_CROSS)
gamepad.update()

print("ok")