class Stock:
    __slots__ = ('_shares', 'name', 'price')
    def __init__(self, name, shares, price):
        self.name = name
        self.shares = shares
        self.price = price

    @property
    def cost(self):
        return self.shares * self.price
    
    @property
    def shares(self):
        return self._shares
    
    @shares.setter
    def shares(self, value):
        if not isinstance(value, int):
            raise TypeError('Expected int')
        self._shares = value
    
    def sell(self, n):
        if self.shares < n:
            raise ValueError(f'You only have {self.shares} cannot sell {n}')
        else:
            self.shares -= n
            
    def __repr__(self):
        return f'Stock({self.name}, {self.shares}, {self.price})'