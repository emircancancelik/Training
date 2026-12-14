from parsers import simulate_price_path
from parsers import summarize



last_prices = []
upper = 0
downer = 0
for i in range(1000):
        
    simulate = simulate_price_path(100,100,i)
    last_prices.append(simulate[-1])

for price in last_prices:
    if 90 < price < 110:
        downer +=1

    if price>120:
        upper +=1

print(downer)
print(upper)
print(min(last_prices))
print(max(last_prices))
print(summarize(last_prices))


