# arrivals   = [900, 940, 950, 1100, 1500, 1800]
# departures = [910, 1200, 1120, 1130, 1900, 2000]
# p   = 1
# i = 1
# j = 1
# n = len(arrivals)
# while i < n and j < n:
#     if arrivals[i] <= departures[j]:
#         i += 1
#         p   += 1
#     else:
#         j -= 1
#         p   += 1
# max = max(min, max)
# print(max)
n = [90, 91, 93, 94, 95]

min_num = n[0]
max_num = n[-1]
n_set = set(n)

for num in range(min_num, max_num + 1):
    if num not in n_set:
        print(f"The missing number is: {num}")
        break