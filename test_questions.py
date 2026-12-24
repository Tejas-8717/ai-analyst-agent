from agent import answer

# (question, values that must appear in the result)
TESTS = [
    ("How many total seats?", [542]),
    ("How many women winners?", [74]),
    ("What is the women percentage?", [13.7]),
    ("Which party won the most seats overall, and how many?", ["BJP", 239]),
    ("Which party won the most seats in Maharashtra, and how many?", ["INC", 13]),
    ("Which constituency had the closest fight, and by what margin?", ["Mumbai North West", 48]),
    ("Which constituency had the highest margin, and what was it?", ["Indore", 1175092]),
    ("How many SC and ST seats are there?", [84, 47]),
]


def found(expected, cells):
    if isinstance(expected, str):
        return any(str(c).lower() == expected.lower() for c in cells)
    return any(isinstance(c, (int, float)) and round(c, 1) == expected for c in cells)


passed = 0
for question, expected in TESTS:
    sql, result = answer(question)
    # tolist() turns database numbers into normal Python numbers
    cells = [] if isinstance(result, str) else [c for row in result.values.tolist() for c in row]
    ok = all(found(value, cells) for value in expected)
    passed += ok
    print("PASS" if ok else "FAIL", question)
    if not ok:
        print("   SQL:", sql)
        print("   Got:", result)

print(f"\n{passed}/{len(TESTS)} passed")
