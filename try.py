import random

target = 5
result = 0

# Keep looping until result equals 5
while result != target:
  result = random.randint(1, 10)
  print(f"Got {result}, trying again...")

print(f"Success! Reached the specified result: {result}")
