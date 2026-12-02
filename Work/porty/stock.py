from .typedproperty import typedproperty, Float, Integer, String

class Stock:
    __slots__ = ('_shares', '_name', '_price')
    
    name = String('name')
    shares = Integer('shares')
    price = Float('price')
    
    def __init__(self, name, shares, price):
        self.name = name
        self.shares = shares
        self.price = price

    @property
    def cost(self):
        return self.shares * self.price
    
    def sell(self, n):
        if self.shares < n:
            raise ValueError(f'You only have {self.shares} cannot sell {n}')
        else:
            self.shares -= n
            
    def __repr__(self):
        return f'Stock({self.name}, {self.shares}, {self.price})'