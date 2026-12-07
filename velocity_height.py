# Final velocity of an object dropped from a given height: v = sqrt(2 * g * h)

gravity = 9.81
height =20
import math
velocity = math.sqrt(2 * gravity * height)
print("An object dropped from", height, "m hits the Earth's surface at", velocity, "m/s")
velocity_kmh = velocity * 3.6
print("or", velocity_kmh, "km/h")
