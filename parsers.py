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




import random 

def main():

    try:
        simulate_price_path(100, -5, 42, 0.05)
    except ValueError as error:
        print("hata:", error)

    print(simulate_price_path(100, 3, 0, 0.05))



def simulate_price_path(start, steps, seed, step_size=0.01):
    determine = 1
    random.seed(seed)
    if steps < 0:
        raise ValueError("negative number")
    price_path = [start]
    for _ in range(steps):
        step_multiplier = random.choice([determine + (determine*step_size), determine - (determine*step_size)])
        price_path.append(price_path[-1]*step_multiplier)
    return price_path

if __name__ == "__main__":
    main()