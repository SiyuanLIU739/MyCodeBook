class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.visited = 0
        self.discount = discount

        self.products = {}
        for i in range(len(products)):
            self.products[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.visited += 1

        bill = 0
        for i in range(len(product)):
            bill += self.products[product[i]] * amount[i]

        if(self.visited == self.n):
            bill = bill * ((100 - self.discount) / 100)
            self.visited = 0

        return bill

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)