from typing import List
class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        xor2no = 0
        for num in nums:
            xor2no ^= num

        lowestBit = xor2no & -xor2no

        a,b=0,0
        for num in nums:
            if lowestBit & num:
                a^= num
            else:
                b^= num

        return [a,b]