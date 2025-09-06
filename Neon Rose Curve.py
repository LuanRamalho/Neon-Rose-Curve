import matplotlib.pyplot as plt, numpy as np

plt.style.use("dark_background")
theta = np.linspace(0, 2*np.pi, 1000)
r = np.sin(7*theta)
x, y = r*np.cos(theta), r*np.sin(theta)
plt.scatter(x, y, c=theta, cmap="plasma", s=5)
plt.axis("equal")
plt.show()