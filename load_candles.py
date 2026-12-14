from candle_theory import Candle
from max_draw import max_drawdown
from parsers import summarize
def main():
    csv_path = read_clean_lines("BTCUSDT_15m.csv")

    candle_list = []
    for price in csv_path[1:]:
        candle_list.append(Candle.from_csv_row(price))
    print(len(candle_list))
    print(candle_list[1].close)
    print(candle_list[-1].close)


    count_up_bullish = 0
    biggest_body = 0
    close_prices = []

    for i in candle_list:
        if i.is_bullish == True:
            count_up_bullish += 1
        if i.body > biggest_body:
            biggest_body = i.body
    for closes in candle_list:
        close_prices.append(closes.close)
    print(max(close_prices))
    print(min(close_prices))
    change_percentage = []
    for i in range(1, len(close_prices)):
        change_percent = (close_prices[i] - close_prices[i-1]) / close_prices[i-1]
        change_percentage.append(change_percent)

    print(len(change_percentage))
    print(summarize(change_percentage))

    print(max_drawdown(close_prices))
    print(biggest_body)
    print(count_up_bullish)

def read_clean_lines(path):
    with open(path) as names_file:
        price_list = []
        for line in names_file:
            cleaned_name = line.strip()
            if cleaned_name:
                price_list.append(cleaned_name)
    return price_list    


if __name__ == "__main__":
    main()