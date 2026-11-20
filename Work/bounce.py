# bounce.py
#
# Exercise 1.5

h = 100
ratio = 3/5

for i in range(10):
    h = h * ratio
    print(h)
    print(round(h, ndigits = 4))