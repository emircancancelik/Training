from parsers import simulate_price_path, summarize
from max_draw import max_drawdown


def main():
    down_result = []
    down_count = 0

    for i in range(1000):
        draw_result = max_drawdown(simulate_price_path(100,1000,i))
        down_result.append(draw_result)

    for value in down_result:
        if value <= -0.25 :   
            down_count +=1



    print(down_count)       
    print(summarize(down_result))
    print(min(down_result))
    print(max(down_result))

if __name__ == "__main__":
    main()