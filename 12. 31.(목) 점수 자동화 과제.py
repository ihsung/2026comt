def sumbit_assignment(on_time, late_min, has_comment, penalty):
    score = 100

    if on_time == 'n':
        score = score - min(10 + late_min // 10, 40)

    if has_comment == 'n':
        score = score - 20

    score = score - min(penalty, 10)

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

on_time = input("정시에 제출했나요? (y/n): ") == "y"

if on_time:
    late_min = 0
else:
    late_min = int(input("몇 분 늦었나요?: "))

has_comment = input("주석을 작성했나요? (y/n): ") == "y"
penalty = int(input("감점 (0~10): "))

print("등급:", sumbit_assignment(on_time, late_min, has_comment, penalty))