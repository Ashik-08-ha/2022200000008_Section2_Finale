def sum_of_odds_from_id(student_id):

    if not isinstance(student_id, str):
        return 0

    cleaned = "".join(student_id.split())

    if cleaned == "":
        return 0

    if not cleaned.isdigit():
        return 0

    digit_sum = sum(int(ch) for ch in cleaned)

    odd_sum = sum(
        num
        for num in range(1, digit_sum + 1)
        if num % 2 != 0
    )

    return odd_sum