from parsers import simulate_price_path, summarize
from max_draw import max_drawdown


def main():
    down_result = []
    down_count = 0
    down2_count = 0
    final_returns = []

    for i in range(1000):
        path = simulate_price_path(100, 33024, i, 0.00258)
        down_result.append(max_drawdown(path))

        final_returns.append((path[-1] / path[0] - 1))

    for value in down_result:
        if value <= -0.577 :   
            down_count +=1

    for final in final_returns:      
        if final <= -0.465:
            down2_count +=1

        

    print(down2_count)
    print(summarize(final_returns))
    print(len(final_returns))
    print(len(down_result))
    print(down_count)       
    print(summarize(down_result))
    print(min(down_result))
    print(max(down_result))

if __name__ == "__main__":
    main()