# def binary_search(nums: list[int], target: int) -> int:
#     left = 0
#     right = len(nums) - 1
#     while left <= right:
#         mid = (left + right) // 2
#         if nums[mid] == target:
#             return mid
#         elif nums[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return -1
# print(binary_search([1, 2, 3, 4, 5, 6], 6))

# def binary_search(nums: list[int], target: int) -> int:
#     left = 0
#     right = len(nums) - 1
#     l = r = -1
#     while left <= right:
#         mid = (left + right) // 2
#         if nums[mid] == target:
#             if nums[mid-1] != target or mid == 0:
#                 l = mid
#                 break
#             else:
#                 right = mid - 1
#         elif nums[mid] > target:
#             right = mid - 1
#         else:
#             left = mid + 1
#     left = 0
#     right = len(nums) - 1
#     while left <= right:
#         mid = (left + right) // 2
#         if nums[mid] == target:
#             if mid == len(nums) - 1 or nums[mid+1] != target:
#                 r = mid
#                 break
#             else:
#                 left = mid + 1
#         elif nums[mid] > target:
#             right = mid - 1
#         else:
#             left = mid + 1
#     if l != -1 and r != -1:
#         return r-l+1
#     return 0
# print(binary_search([2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4], 3))

# nums = [1, 0, 1]
# k = 1
# n = len(nums)
#
# p = {}
# amount = 0
# for i in range(n):
#     amount += p.get((k-nums[i]%k)%k, 0)
#     p[nums[i]%k] = p.get(nums[i]%k, 0) + 1
#
# print(amount)

# def search_insert(nums: list[int], target: int) -> int:
#     left = 0
#     n = len(nums)
#     right = n - 1
#     while left <= right:
#         mid = (left + right) // 2
#         if nums[mid] >= target:
#             right = mid - 1
#         else:
#             left = mid + 1
#     return left
#
#
# print(search_insert([1, 1, 1, 1, 1, 1, 1, 3, 5, 5, 5, 7, 9], 5))

# def integer_sqrt(x: int) -> int:
#     left = 0
#     right = x
#     while left <= right:
#         mid = (left + right) // 2
#         print(left, right)
#         if mid**2 > x:
#             right = mid - 1
#         else:
#             left = mid + 1
#     return right
# print(integer_sqrt(10))


# def max_rope_length(ropes: list[int], k: int) -> int:
#     left = 1
#     right = max(ropes)
#     while left <= right:
#         mid = (left + right) // 2
#         res = 0
#         for rope in ropes:
#             res += rope // mid
#         if res >= k:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return right
# print(max_rope_length([4], 4))

# def min_capacity(weights: list[int], d: int) -> int:
#     min_weight = max(weights)
#     max_weight = sum(weights)
#     while min_weight <= max_weight:
#         current_weight = (min_weight + max_weight) // 2
#
#         k = 0
#         temp_weight = 0
#         for weight in weights:
#             if temp_weight + weight <= current_weight:
#                 temp_weight += weight
#             else:
#                 temp_weight = weight
#                 k += 1
#         if k+1 > d:
#             min_weight = current_weight + 1
#         else:
#             max_weight = current_weight - 1
#     return min_weight
#
# print(min_capacity([3, 2, 2, 4, 1, 4], 3))


# Задача  LeetCode 1482

def minDays(bloomDay: list[int], m: int, k:int) -> int:
    min_days = min(bloomDay)
    max_days = max(bloomDay)
    if k*m > len(bloomDay):
        return -1
    else:
        while min_days <= max_days:
            current_days = (min_days + max_days) // 2
            c = 0
            temp = 0
            for i in range(len(bloomDay)):
                if bloomDay[i] <= current_days:
                    temp += 1
                else:
                    c += temp // k
                    temp = 0
            c += temp // k
            if c >= m:
                max_days = current_days - 1
            else:
                min_days = current_days + 1
        return min_days



print(minDays([7, 7, 7, 7, 12, 7, 7], 2, 3))