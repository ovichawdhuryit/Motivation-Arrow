import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

# ====================== SETTINGS ======================
fig, ax = plt.subplots(figsize=(5,6), facecolor='black')
ax.set_facecolor('black')
ax.set_xlim(-6, 6)
ax.set_ylim(-5, 6.5)
ax.axis('off')

plt.title('SUCCESS', color='white', fontsize=34, pad=50, fontweight='bold')

# All circles touch the same bottom point
bottom_y = -3.8
radii = [1.4, 2.4, 3.5, 4.7]
zone_names = ['Comfort Zone', 'Fear Zone', 'Learning Zone', 'Growth Zone']
colors = ['#ffffff', "#ef9c1e", "#ef1a1a", "#25db28"]

circles = []
for r, name, color in zip(radii, zone_names, colors):
    # Center Y is adjusted so bottom of every circle is at bottom_y
    center_y = bottom_y + r
    
    circle = plt.Circle((0, center_y), r, fill=False, color=color, linewidth=4.5, alpha=0.9)
    ax.add_patch(circle)
    circles.append(circle)
    
    # Zone labels (placed near the top of each circle)
    ax.text(0, center_y + r + 0.2, name, color='white', fontsize=12, ha='center', va='bottom', alpha=0.9)

# The glowing bullet / rocket
bullet, = ax.plot([], [], 'o', markersize=30, color='white', markeredgecolor="#24241e", markeredgewidth=3)
glow, = ax.plot([], [], 'o', markersize=18, color='white', alpha=0.28)

# Trail
trail, = ax.plot([], [], color='#ffff80', linewidth=6, alpha=0.75)

x_trail = []
y_trail = []

success_text = ax.text(0, 5.8, '', color='#ffff80', fontsize=28, ha='center', fontweight='bold')

def init():
    bullet.set_data([], [])
    glow.set_data([], [])
    trail.set_data([], [])
    success_text.set_text('')
    return bullet, glow, trail, success_text

def animate(frame):
    t = frame / 140.0
    y = -4.2 + t * 10.5                     # Start from bottom and go up
    
    bullet.set_data([0], [y])
    glow.set_data([0], [y])
    
    # Trail
    x_trail.append(0)
    y_trail.append(y)
    if len(x_trail) > 30:
        x_trail.pop(0)
        y_trail.pop(0)
    trail.set_data(x_trail, y_trail)
    
    # Breaking ring effect
    for i, r in enumerate(radii):
        center_y = bottom_y + r
        if abs(y - center_y) < 0.65:        # When bullet is near the ring
            circles[i].set_linewidth(8.5)
            circles[i].set_color('#ffff80')
            circles[i].set_alpha(1.0)
        else:
            circles[i].set_linewidth(4.5)
            circles[i].set_color(colors[i])
            circles[i].set_alpha(0.9)
    
    if y > 5.2:
        success_text.set_text('SUCCESS')
    
    return bullet, glow, trail, success_text

ani = FuncAnimation(fig, animate, frames=190, init_func=init, 
                    interval=35, blit=False, repeat=True)

plt.tight_layout()
plt.show()