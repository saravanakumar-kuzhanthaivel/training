students = [
    ("Alice", 92, "A"),
    ("Bob", 78, "C"),
    ("Charlie", 85, "B"),
]

# Print header and divider
print(f"{'Name':<20}  {'Marks':^6}  {'Grade':^6}")
#print("-" * 30)

# Print rows
for name, marks, grade in students:
    print(f"{name:<20}  {marks:^6}  {grade:^6}")