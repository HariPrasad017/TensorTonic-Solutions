import math

def rolling_std(values: list, window: int) -> list:
    """
    Returns the population standard deviation of every complete window.
    """
    result =[]
    for i in range(len(values)-window+1):
        curr_window = values[i : i + window]
        
        mean = sum(curr_window)/window
        sqr_diff = [(x - mean)**2  for x in curr_window]
        varience = sum(sqr_diff)/(window )
        std = math.sqrt(varience)

        result.append(std)
    return result
        
    pass