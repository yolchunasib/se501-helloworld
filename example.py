import sys


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


assert celsius_to_fahrenheit(0) == 32
assert celsius_to_fahrenheit(100) == 212

# İstifadə: python3 example.py 25 30.5   (arqument verilməsə nümunə dəyərlər çıxır)
for c in map(float, sys.argv[1:] or [0, 25, 100]):
    print(f"{c}°C = {celsius_to_fahrenheit(c):.1f}°F")
