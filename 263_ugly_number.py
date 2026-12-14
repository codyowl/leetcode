class Solution:
    def isUgly(self, n: int) -> bool:
        # the inputs are pretty straight, our number should not have any prime factors other than 2,3,5 -> we need to keep on divide our number with 2,3,5 it could be any number of times until it reaches 1, in the mid if its get any other prime factors or if its not reaching 1 its not an ugly number
        # iterargint the given prime factors and using module division and floor divison 
        # handling negative number
        if n<=0 :
            return False
        for p in [2,3,5]:
            while n % p == 0:
                n //= p
        # if our iterative division reached one its true
        return n == 1         