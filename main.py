from mlx import Mlx
import numpy

WIDTH = 512
HEIGHT = 512

ESC_CODE = 65307

CLIENT_MSG_EVENT = 33
KEY_PRESS_EVENT = 2

def on_exit(interface):
	interface.mlx_loop_exit(interface.ctx)

def on_key_press(keycode, interface):
	if keycode == ESC_CODE:
		interface.mlx_loop_exit(interface.ctx)

def render(interface : Mlx):
	interface.mlx_put_image_to_window(interface.ctx, window, img, 0, 0)

interface = Mlx()
interface.ctx = interface.mlx_init()
window = interface.mlx_new_window(interface.ctx, 512, 512, "A-MAZE-ING")

img = interface.mlx_new_image(interface.ctx, WIDTH, HEIGHT)
buffer, bpp, line_len, endianess = interface.mlx_get_data_addr(img)

framebuffer = numpy.frombuffer(buffer, dtype=numpy.uint32).reshape((HEIGHT, (line_len // 4)))

x = numpy.arange(WIDTH, dtype=numpy.uint32)
y = numpy.arange(WIDTH, dtype=numpy.uint32)

r = x * 255 // (WIDTH - 1)
g = 255 - (y * 255 // (HEIGHT - 1))
b = 255

framebuffer[:HEIGHT, :WIDTH] = (255 << 24) | (r[numpy.newaxis, :] << 16) | (g[:, numpy.newaxis] << 8) | b

interface.mlx_hook(window, CLIENT_MSG_EVENT, 0, on_exit, interface)
interface.mlx_hook(window, KEY_PRESS_EVENT, 1 << 0, on_key_press, interface)

interface.mlx_loop_hook(interface.ctx, render, interface)
interface.mlx_loop(interface.ctx)