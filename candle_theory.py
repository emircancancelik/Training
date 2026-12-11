def main():
    information = "1767225600000,87648.21000000,87816.00000000,87632.74000000,87742.61000000,86.09755000"
    candle_result = Candle.from_csv_row(information)
    print(candle_result.body)
    print(candle_result.candle_range)
    print(candle_result.is_bullish)

class Candle:

    def __init__(self, open_price, high_price, low_price, close_price, volume):
        self.open = open_price
        self.high = high_price
        self.low = low_price
        self.close = close_price
        if volume < 0:
            raise ValueError("volume must be positive")
        self.volume = volume

    @property
    def body(self):

        return abs(self.close - self.open)
    
    @property
    def candle_range(self):
        
        return abs(self.high - self.low)
    
    @property
    def is_bullish(self):
        if self.close > self.open:
            return True
        else:
            return False
    @classmethod
    def from_csv_row(cls,line):
        open_time, open_price, high_price, low_price, close_price, volume = line.split(",")

        return cls(float(open_price), float(high_price), float(low_price), float(close_price), float(volume))

if __name__ == "__main__":
    main()

