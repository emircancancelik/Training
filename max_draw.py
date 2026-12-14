

def main():
    print(round(max_drawdown([100, 120, 90, 110, 80, 130]), 4))   # -0.3333
    print(round(max_drawdown([10, 11, 12]), 4))   
    print(round(max_drawdown([])))
    
def max_drawdown(prices):
    if not prices:
        raise ValueError("prices list must not be empty")

    high = prices[0]
    worst = 0.0
    for price in prices:
        if price > high:
            high = price   
        values = (price - high) / high
        if values < worst: 
            worst = values    
    return worst



if __name__ == "__main__":
    main()