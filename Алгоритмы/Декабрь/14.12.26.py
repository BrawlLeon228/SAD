# 14
# class Solution:
#     def minimumTime(self, time: list[int], totalTrips: int) -> int:
#         mT = min(time)
#         min_time = mT
#         max_time = totalTrips * mT
#
#         while min_time <= max_time:
#             current_time = (min_time + max_time) // 2
#             total = 0
#             for i in range(len(time)):
#                 total += current_time // time[i]
#             if total >= totalTrips:
#                 max_time = current_time - 1
#             else:
#                 min_time = current_time + 1
#
#         return min_time



nums = [5, 3, 8, 1, 4]

def find_min_index(nums: list[int], start: int) -> int:
    index_of_min = start
    minimal = nums[start]
    for i in range(start, len(nums)):
        if minimal > nums[i]:
            minimal = nums[i]
            index_of_min = i
    return index_of_min

def selection_sort(nums: list[int]) -> list[int]:
    for i in range(len(nums)):
        current_min = find_min_index(nums, i)
        temp = nums[i]
        nums[i] = nums[current_min]
        nums[current_min] = temp
    return nums
print(selection_sort([1, 3, 8, 5, 4]))