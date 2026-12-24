# My School Subject Planner (ACP complete solution, DSCM2L2). Python 3 standard library only.
# Time: O(n log n) because sorted() orders each set for printing; the set operations are O(n)
# on average. Space: O(n) (n = number of subjects).

# A: a fixed student card: (name, grade, section). It must not change.
card = ("Maya", 9, "B")

print("Student:", card[0])
print("Grade and section:", card[1:3])

# B: the subjects as typed from the timetable (some are typed twice).
monday_list = ["Maths", "Science", "English", "Maths", "Art"]
tuesday_list = ["Maths", "History", "English", "Music", "History"]

monday = set(monday_list)
tuesday = set(tuesday_list)
print("Monday:", len(monday), sorted(monday))

monday.discard("Art")
tuesday.add("Computing")
monday.discard("Dance")
print("Monday:", sorted(monday))
print("Tuesday:", sorted(tuesday))

print("Both days:", sorted(monday.intersection(tuesday)))
print("Either day:", sorted(monday.union(tuesday)))
print("Only Monday:", sorted(monday.difference(tuesday)))
print("Exactly one day:", sorted(monday.symmetric_difference(tuesday)))