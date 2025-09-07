# Set MAX and MIN
MAX = 10
MIN = 0
# Set y to a value
y = 12
# Test whether y is above MAX
print("y is above MAX:", y > MAX)
# Test whether y is below MIN
print("y is below MIN:", y < MIN)
# Set x to a value
x = 5
# Test whether x is between MIN and MAX but does not equal MAX nor MIN
print("x is between MIN and MAX, not equal to either:", x > MIN and x < MAX)
# Test whether x is within MIN up to MAX but does not equal MAX
print("x is between MIN and MAX (inclusive MIN, exclusive MAX):", x >= MIN and x < MAX)
# Test whether x is above MIN up to and including MAX
print("x is between MIN and MAX (exclusive MIN, inclusive MAX):", x > MIN and x <= MAX)
