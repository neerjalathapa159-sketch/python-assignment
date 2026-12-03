chart = [
    ["Empty", "Empty", "Empty", "Empty"],
    ["Empty", "Empty", "Empty", "Empty"],
    ["Empty", "Empty", "Empty", "Empty"]
]

name = input("Student name: ")
row = int(input("Row (0-2): "))
col = int(input("Seat (0-3): "))

chart[row][col] = name

print(chart[0])
print(chart[1])
print(chart[2])

print("Empty seats in Row 0:", chart[0].count("Empty"))
print("Empty seats in Row 1:", chart[1].count("Empty"))
print("Empty seats in Row 2:", chart[2].count("Empty"))