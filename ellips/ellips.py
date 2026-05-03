import matplotlib.pyplot as plt

# Ellipse parameters
a = 8
b = 6

# Lists to store first quadrant points
x_points = []
y_points = []

# Precompute squares
a2 = a**2
b2 = b**2

# --- REGION 1 ---
x = 0
y = b
dx = 2*b2*x
dy = 2*a2*y
p1 = b2 - a2*b + 0.25*a2

while dx < dy:
    x_points.append(x)
    y_points.append(y)
    
    x += 1
    dx = 2*b2*x
    
    if p1 < 0:
        p1 += dx + b2
    else:
        y -= 1
        dy = 2*a2*y
        p1 += dx - dy + b2

# --- REGION 2 ---
p2 = b2*(x + 0.5)**2 + a2*(y - 1)**2 - a2*b2

while y >= 0:
    x_points.append(x)
    y_points.append(y)
    
    if p2 < 0:
        x += 1
        y -= 1
        p2 += 2*b2*x - 2*a2*y + a2
    else:
        y -= 1
        p2 += -2*a2*y + a2

# --- Mirror points to all quadrants ---
all_x = []
all_y = []

for i in range(len(x_points)):
    all_x.extend([ x_points[i], -x_points[i],  x_points[i], -x_points[i]])
    all_y.extend([ y_points[i],  y_points[i], -y_points[i], -y_points[i]])

# --- Plot the ellipse ---
plt.figure(figsize=(6,6))
plt.scatter(all_x, all_y, color='blue')
plt.title("Midpoint Ellipse Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis('equal')
plt.show()
