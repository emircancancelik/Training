
for item in ["10","abc","3.5"]:
    try:
        print(float(item))
    except ValueError:
        print("hata:",item)



def main():
    print(parse_price("$1,234.50"))
    print(parse_price("42"))
    try:
        parse_price("abc")
    except ValueError as error:
        print(error)
    for bad_input in ["abc", "-5","0"]:
        try:
            parse_price(bad_input)
        except ValueError as error:
            print(bad_input, "->", error)


def parse_price(text):

    cleaned = text.strip().lstrip("$").replace(",","")
    try:
        price = float(cleaned)
    except ValueError:
        raise ValueError("invalid price")
    if price <= 0:
        raise ValueError("price must be positive")
    return price   
    
main()






import statistics

def main():
    print(summarize([70,80,90,100]))
    print(summarize([1, 2, 3, 4]))
    print(summarize([5]))
    try:
        print(summarize([]))
    except ValueError as error:
        print(error)

def summarize(returns):
    if not returns:
        raise ValueError("no data")    
    
    mean = statistics.mean(returns)
    median = statistics.median(returns)
    
    try:
        stdev = statistics.stdev(returns)
    except statistics.StatisticsError:
        stdev = None

     
    return {"mean": mean, "median": median, "stdev":stdev }


main()




import random 

def main():
    try:
        simulate_price_path(100, -5, 42)
    except ValueError as error:
        print("hata:", error)

    path_a = simulate_price_path(100, 10, 42)
    path_b = simulate_price_path(100, 10, 42)
    print(path_a == path_b)

    print(simulate_price_path(100, 0, 42))
def simulate_price_path(start, steps, seed):
    random.seed(seed)
    if steps < 0:
        raise ValueError("negative number")
    price = [start]
    for _ in range(steps):
        a = random.choice([1.01,0.99])
        price.append(price[-1]*a)
    return price




main()