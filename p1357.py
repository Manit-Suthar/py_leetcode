# from itertools import cycle
# from math import sumprod


# class Cashier:
#     def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
#         self.price = dict(zip(products, prices)).get
#         self.percents = cycle([100] * (n - 1) + [100 - discount])  # what each next customer pays

#     def getBill(self, product: list[int], amount: list[int]) -> float:
#         return sumprod(map(self.price, product), amount) * next(self.percents) / 100

from collections import defaultdict
from typing import List


class Cashier:
    from collections import defaultdict
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.x = discount
        self.mp = defaultdict(int)
        for i in range(len(products)):
            self.mp[products[i]] = prices[i]
        self.ctr = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.ctr += 1
        bill = 0
        for i in range(len(product)):
            bill += self.mp[product[i]] * amount[i]
        if (self.ctr % self.n == 0):
            disc = (self.x/100) * bill
            bill -= disc
        return bill