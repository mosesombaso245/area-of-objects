# TASK 2: AI Application to Calculate Areas of Objects
import math

print("=" * 50)
print("ALIZO METAL COMPANY - AI AREA CALCULATOR")
print("=" * 50)

# Input trapezium dimensions
print("\nTRAPEZIUM DIMENSIONS:")
a = float(input("Enter length of first parallel side (a) in cm: "))
b = float(input("Enter length of second parallel side (b) in cm: "))
h = float(input("Enter height (h) in cm: "))

# Input circle dimensions
print("\nCIRCLE DIMENSIONS:")
r = float(input("Enter radius (r) in cm: "))

# Calculate areas
area_trapezium = 0.5 * (a + b) * h
area_circle = math.pi * (r ** 2)
area_shaded = area_trapezium - area_circle

# Display results
print("\n" + "=" * 50)
print("CALCULATION RESULTS")
print("=" * 50)
print(f"Area of Trapezium: {area_trapezium:.2f} cm²")
print(f"Area of Circle: {area_circle:.2f} cm²")
print(f"Area of Shaded Region: {area_shaded:.2f} cm²")
print("=" * 50)

if area_shaded > 0:
    print("AI Insight: Trapezium is larger than the circle.")
else:
    print("AI Warning: Circle area exceeds trapezium area!")
print("=" * 50)