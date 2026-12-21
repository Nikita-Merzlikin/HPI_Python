# Лабораторна робота №6 — варіант 7
# Мерзлікін Микита Олегович, КН-226с

import numpy as np
import matplotlib.pyplot as plt
from itertools import combinations
from pathlib import Path

A = np.array([[3.2, 8.8], [-14.2, 10.8], [20.3, -7.2]])
b = np.array([89., 125., 142.])
labels = [
    r'$3.2x_1+8.8x_2=89$',
    r'$-14.2x_1+10.8x_2=125$',
    r'$20.3x_1-7.2x_2=142$'
]
colors = ['#8E245D', '#087E83', '#956421']
styles = ['--', '-.', ':']

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['svg.fonttype'] = 'none'
output_dir = Path('figures')
output_dir.mkdir(exist_ok=True)

def line_y(i, x):
    return (b[i] - A[i, 0] * x) / A[i, 1]

def save_figure(fig, name):
    for ext in ['jpg', 'png', 'svg']:
        fig.savefig(output_dir / f'{name}.{ext}', dpi=100,
                    facecolor='white')

x = np.linspace(-4, 25, 600)
xlim = (-4, 25)
ylim = (-9, 49)
print('Матриця коефіцієнтів:')
print(A)
print('Вектор правих частин:', b)

fig, axes = plt.subplots(1, 3, figsize=(16, 5), dpi=100, sharey=True)

for i, ax in enumerate(axes):
    ax.plot(x, line_y(i, x), color=colors[i],
            linestyle=styles[i], linewidth=2.5, label=labels[i])
    ax.set(xlim=xlim, ylim=ylim, xlabel=r'$x_1$',
           title=f'Пряма {i + 1}')
    ax.grid(True, color='#C0C6CE', linestyle=':', linewidth=0.8)
    ax.legend(loc='upper left')

axes[0].set_ylabel(r'$x_2$')
fig.suptitle('Окремі графіки рівнянь', fontsize=16)
fig.tight_layout()
save_figure(fig, 'separate_lines')
plt.show()

pairs = list(combinations(range(3), 2))
points = np.array([np.linalg.solve(A[[i, j]], b[[i, j]])
                   for i, j in pairs])
point_names = ['A', 'B', 'C']

for name, (i, j), point in zip(point_names, pairs, points):
    assert np.allclose(A[[i, j]] @ point, b[[i, j]])
    print(f'{name}: L{i + 1} ∩ L{j + 1} = '
          f'({point[0]:.4f}; {point[1]:.4f})')
print('Усі точки перевірено підстановкою в рівняння.')

fig, ax = plt.subplots(figsize=(16, 8), dpi=100)
for i in range(3):
    ax.plot(x, line_y(i, x), color=colors[i],
            linestyle=styles[i], linewidth=2.5, label=labels[i])

# Зафарбована область між трьома прямими
pA, pB, pC = points
triangle_x = np.linspace(pA[0], pC[0], 600)
lower = np.maximum(line_y(0, triangle_x), line_y(2, triangle_x))
ax.fill_between(triangle_x, lower, line_y(1, triangle_x),
                color='#8DC5BA', alpha=0.45, linewidth=0,
                label='Область перетину')

ax.set(xlim=xlim, ylim=ylim, xlabel=r'$x_1$', ylabel=r'$x_2$',
       title='Система трьох рівнянь — варіант 7')
ax.grid(True, color='#AEB6C2', linestyle=':', linewidth=0.9)
ax.legend(loc='upper left', framealpha=0.95)

# Позначаємо точки перетину та координати
ax.scatter(points[:, 0], points[:, 1], color='#202631',
           s=65, zorder=5)
offsets = [(-12, 15), (8, -24), (-4, 14)]
for name, point, offset in zip(point_names, points, offsets):
    ax.annotate(f'{name} ({point[0]:.2f}; {point[1]:.2f})',
                xy=point, xytext=offset, textcoords='offset points',
                ha='right' if name == 'A' else 'left',
                fontsize=11,
                arrowprops=dict(arrowstyle='->', color='#505760'),
                bbox=dict(facecolor='white', edgecolor='none', alpha=0.9))

# Кут нахилу підписів з урахуванням масштабів осей
fig.tight_layout()
fig.canvas.draw()
label_positions = [4.5, 10.0, 16.0]
for i, x_pos in enumerate(label_positions):
    slope = -A[i, 0] / A[i, 1]
    degrees = np.degrees(np.arctan(slope))
    pos = (x_pos, line_y(i, x_pos))
    angle = ax.transData.transform_angles([degrees], [pos])[0]
    ax.text(*pos, labels[i], color=colors[i],
            rotation=angle, rotation_mode='anchor',
            ha='center', va='center', fontsize=11,
            bbox=dict(facecolor='white', edgecolor='none',
                      pad=2, alpha=0.95))

save_figure(fig, 'combined_lines')
plt.show()

print(f"{'Файл':<28} {'Байт':>12} {'КіБ':>10}")
for name in ['separate_lines', 'combined_lines']:
    for ext in ['jpg', 'png', 'svg']:
        file = output_dir / f'{name}.{ext}'
        size = file.stat().st_size
        print(f'{file.name:<28} {size:>12} {size/1024:>10.2f}')

