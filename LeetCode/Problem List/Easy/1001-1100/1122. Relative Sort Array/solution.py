class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        result = []
        arr1_copy = arr1.copy()
        for num_for_arr2 in arr2:
            num_for_arr2
            for num_for_arr1 in arr1:
                num_for_arr1
                if num_for_arr1 == num_for_arr2:
                    result.append(num_for_arr1)
                    arr1_copy.remove(num_for_arr1)
        arr1_copy.sort()
        return (result + arr1_copy)