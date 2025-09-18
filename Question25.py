# Question: Polar Coordinates
# link : https://www.hackerrank.com/challenges/polar-coordinates/problem?isFullScreen=true
#Answer:
import cmath

z = complex(input())

modulus = abs(z)
phase = cmath.phase(z)

print(f"{modulus:.3f}")
print(f"{phase:.3f}")