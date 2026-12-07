# Final velocity of a free falling object after given time
gravity = 1.62
time = 2.0
velocity = round(gravity * time, 2)
print("After", time, "s a free falling object reaches", velocity, "m/s")
velocity_kmh = 3.6 * velocity
print("or", velocity_kmh, "km/h")
print("under moon gravity of", gravity, "m/s2")
