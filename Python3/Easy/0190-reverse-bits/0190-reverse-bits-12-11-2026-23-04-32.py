class Solution:
    def reverseBits(self, n: int) -> int:
        bits = []

        for _ in range(32):
            bits.append(n % 2)
            n //= 2

        ans = 0
        for bit in bits:
            ans = ans * 2 + bit
        
        return ans