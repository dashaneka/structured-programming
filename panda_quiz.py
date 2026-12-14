scores = [80, 40, 60]
pass_mark = 60
passed = 0

for score in scores:
    if score >= pass_mark:
        passed += 1

print("Students who passed:", passed)
print("Dumplings earned:", passed)
