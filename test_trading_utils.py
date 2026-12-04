from trading_utils import percent_change, classify_return


def test_percent_change_increase():
    up_change = percent_change(100,110)
    assert up_change == 10

def test_percent_change_decrease():
    down_change = percent_change(200,150)
    assert down_change == -25

def test_percent_change_zero_old():
    zero_old = percent_change(0,5)
    assert zero_old == None
    
def test_percent_change_no_change():
    no_change = percent_change(50,50)
    assert no_change == 0.0



def test_small():
    assert classify_return(7) == "strong_up"

def test_big():
    assert classify_return(5) == "up"

def test_equal():
    assert classify_return(0) == "flat"

def test_between():
    assert classify_return(-5) == "down"

def test_up():
    assert classify_return(-5.1) == "strong_down"


