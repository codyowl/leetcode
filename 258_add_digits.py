class Solution:
    def addDigits(self, num: int) -> int:
        # we need to take each digit out of given number and sum it, the thumb rule for all these types of problems are "%" and "//" => to extract and exclude for ex : 38 % 10 => extract the last digit which is 8 now 38 // 10 will exclude 8 leaving three 38 % 10 = 8 , 38 // 10 = 3
        # we need to ensure if the digit is not single
        while num >= 10:
            digit_sum = 0
            # here we are ensuring if the num is greater than 0 because at one point num will break down to 0 when we keep on extract and exclude
            while num > 0:
                # applying the thumb rule
                extracted_digit = num % 10
                digit_sum += extracted_digit
                num //= 10
            # at final phase num will become 0 so we need to calculate the final remains
            num = digit_sum
        return num