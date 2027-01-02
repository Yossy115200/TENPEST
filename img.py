import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, CheckButtons

iq = np.memmap('capture.iq', dtype='<c8', mode='r')
envelope = np.abs(iq)
signal = envelope - np.mean(envelope)

initial_width = 3650
initial_offset = 0


def make_image(line_width, offset, flip_x, flip_y, rotate):
    usable = signal[offset:]
    line_count = len(usable) // line_width
    image = usable[:line_width * line_count].reshape(line_count, line_width)

    if flip_x:
        image = np.fliplr(image)
    if flip_y:
        image = np.flipud(image)
    if rotate:
        image = np.rot90(image)
    return image


image = make_image(initial_width, initial_offset, False, False, False)

fig, ax = plt.subplots(figsize=(12, 8))
plt.subplots_adjust(bottom=0.28)
vmin, vmax = np.percentile(image, [1, 99])
artist = ax.imshow(
    image,
    cmap='gray',
    aspect='auto',
    interpolation='nearest',
    vmin=vmin,
    vmax=vmax,
)
ax.set_title(f'scan line width={initial_width}, lines={image.shape[0]}')
fig.colorbar(artist, ax=ax)

line_width_ax = fig.add_axes((0.12, 0.19, 0.76, 0.04))
line_width_slider = Slider(
    ax=line_width_ax,
    label='scan line width',
    valmin=100,
    valmax=10000,
    valinit=initial_width,
    valstep=1,
)

contrast_ax = fig.add_axes((0.12, 0.02, 0.76, 0.04))
contrast_slider = Slider(
    ax=contrast_ax,
    label='contrast span (%)',
    valmin=10,
    valmax=100,
    valinit=98,
    valstep=1,
)

offset_ax = fig.add_axes((0.12, 0.12, 0.76, 0.04))
offset_slider = Slider(
    ax=offset_ax,
    label='horizontal offset',
    valmin=0,
    valmax=266,
    valinit=initial_offset,
    valstep=1,
)

flip_ax = fig.add_axes((0.89, 0.10, 0.09, 0.12))
flip_buttons = CheckButtons(
    flip_ax,
    ['flip X', 'flip Y', 'rotate 90'],
    [False, False, False],
)


def refresh(_=None):
    line_width = int(line_width_slider.val)
    offset = int(offset_slider.val)
    flip_x = bool(flip_buttons.get_status()[0])
    flip_y = bool(flip_buttons.get_status()[1])
    rotate = bool(flip_buttons.get_status()[2])
    image = make_image(line_width, offset, flip_x, flip_y, rotate)

    span = float(contrast_slider.val)
    edge = (100 - span) / 2
    vmin, vmax = np.percentile(image, [edge, 100 - edge])
    artist.set_data(image)
    height, width = image.shape
    artist.set_extent((-0.5, width - 0.5, height - 0.5, -0.5))
    artist.set_clim(vmin=vmin, vmax=vmax)
    ax.set_title(f'scan line width={line_width}, lines={height}')
    ax.set_xlim(-0.5, width - 0.5)
    ax.set_ylim(height - 0.5, -0.5)
    fig.canvas.draw_idle()

line_width_slider.on_changed(refresh)
offset_slider.on_changed(refresh)
contrast_slider.on_changed(refresh)
flip_buttons.on_clicked(refresh)
plt.show()