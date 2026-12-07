from mlx import Mlx

ESC_CODE = 65307
CLIENT_MSG = 33

def on_exit(interface):
	interface.mlx_loop_exit(interface.ctx)

def on_key_press(keycode, interface):
	if keycode == ESC_CODE:
		interface.mlx_loop_exit(interface.ctx)


interface = Mlx()
interface.ctx = interface.mlx_init()
window = interface.mlx_new_window(interface.ctx, 512, 512, "A-MAZE-ING")

interface.mlx_hook(window, CLIENT_MSG, 0, on_exit, interface)
interface.mlx_key_hook(window, on_key_press, interface)

interface.mlx_loop(interface.ctx)