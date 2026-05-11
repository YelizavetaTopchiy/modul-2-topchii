array = [2, 1, -7, -8, 1, 0, -2, 1, -2, 1, 2, -6, -7, -9, 0, 6, 1, 8, 4, 4, -1, 1, 12]

unique_values = sorted(set(array))

first_min_value = unique_values[0]
second_min_value = unique_values[1]

first_min_index = array.index(first_min_value)
second_min_index = array.index(second_min_value)

left_index = min(first_min_index, second_min_index)
right_index = max(first_min_index, second_min_index)

print("Масив 22 елементів:")

for i in range(len(array)):
    if i == first_min_index or i == second_min_index:
        print(f"{array[i]}*", end=" ")
    else:
        print(array[i], end=" ")

print("\n")

count_before = left_index
count_between = right_index - left_index - 1
count_after = len(array) - right_index - 1

print(f"Кількість елементів до першого мінімального: {count_before}")
print(f"Кількість елементів між двома мінімальними: {count_between}")
print(f"Кількість елементів після другого мінімального: {count_after}")


def compare(a, b):
    if a < b:
        return "<"
    elif a > b:
        return ">"
    else:
        return "="


print(
    f"{count_before} {compare(count_before, count_between)} "
    f"{count_between} {compare(count_between, count_after)} {count_after}"
)