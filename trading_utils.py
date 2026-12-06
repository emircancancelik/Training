
def percent_change(old, new):
    if old == 0:
        return None
    return ((new-old)/old * 100)

def percent_changes(old_prices,new_prices):
    percentage_change = []
    for i in range(len(old_prices)):
        if old_prices[i] == 0:
            percentage_change.append(None)
        else:
            percentage_change.append((new_prices[i]-old_prices[i]) / old_prices[i] * 100)

    return percentage_change


def position_size(balance, risk_pct, entry, stop):
    if entry == stop:
        return None
    
    risk_amount = balance * risk_pct / 100# if price comes to stop price we gonna lose how much money?
    unit_risk = abs(entry - stop)

    return risk_amount/unit_risk


def classify_return(r):
    if r < -5:
        return "strong_down"
    elif -5<=r<0: 
        return "down"
    elif r==0:
        return "flat"
    elif 0<r<=5:
        return "up"
    else:
        return "strong_up"

def is_leap_year(year):

    if year%4== 0 and year%100 != 0 or year % 400 == 0:
        return True
    else:
        return False



def count_up_days(prices):
    count_up_day = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i-1]:
            count_up_day+=1
        else:
            continue
    
    return count_up_day

def running_max(prices):
    current_max = prices[0]
    currents_max = []
    for prices in prices:
        if current_max >= prices:
            prices = current_max
            currents_max.append(prices)
        elif current_max < prices:
            current_max = prices
            currents_max.append(prices)
    return currents_max

def moving_average(prices,window):
    moving_averages = []
    for i in range(len(prices) - window + 1):
        window_total = 0
        for j in range(i, i + window):
            window_total += prices[j]
        moving_averages.append(window_total / 3)
    return moving_averages


def doubling_time(rate_pct):
    value = 1
    steps = 0

    while value < 2:
        value = value * (1 + rate_pct / 100)
        steps+=1
    
    return steps

