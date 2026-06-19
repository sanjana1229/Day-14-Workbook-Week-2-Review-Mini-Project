import numpy as np
import cv2
import math

# Create a white canvas
canvas = np.ones((500, 500, 3), dtype="uint8") * 255
center = (250, 250)
radius = 200

# Draw clock outline
cv2.circle(canvas, center, radius, (0, 0, 0), 5)

# Hour markers
for hour in range(12):
    angle = math.radians(hour * 30 - 90)  # 360/12 = 30 degrees
    inner_x = int(center[0] + (radius - 20) * math.cos(angle))
    inner_y = int(center[1] + (radius - 20) * math.sin(angle))
    outer_x = int(center[0] + radius * math.cos(angle))
    outer_y = int(center[1] + radius * math.sin(angle))
    thickness = 5 if hour % 3 == 0 else 2
    cv2.line(canvas, (inner_x, inner_y), (outer_x, outer_y), (0, 0, 0), thickness)

    # Add hour numbers (skip 12 at the top)
    if hour != 0:
        num_x = int(center[0] + (radius - 40) * math.cos(angle))
        num_y = int(center[1] + (radius - 40) * math.sin(angle)) + 10
        cv2.putText(canvas, str(hour), (num_x - 10, num_y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)

# Hands (showing ~10:10)
# Hour hand at 10
hour_angle = math.radians(300 - 90)
hour_end = (int(center[0] + 100 * math.cos(hour_angle)),
            int(center[1] + 100 * math.sin(hour_angle)))
cv2.line(canvas, center, hour_end, (0, 0, 0), 8)

# Minute hand at 2
min_angle = math.radians(60 - 90)
min_end = (int(center[0] + 140 * math.cos(min_angle)),
           int(center[1] + 140 * math.sin(min_angle)))
cv2.line(canvas, center, min_end, (0, 0, 0), 4)

# Center dot
cv2.circle(canvas, center, 8, (0, 0, 0), -1)

# Show and save
cv2.imshow("Analog Clock", canvas)
cv2.waitKey(0)
cv2.imwrite("clock.png", canvas)
cv2.destroyAllWindows()
