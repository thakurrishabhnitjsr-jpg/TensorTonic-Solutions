def cumulative_returns(returns: list) -> list:
    """
    Returns the compounded cumulative return after every period.
    """
    unit=1
    w=[]
    for i in returns:
        unit=unit*(1+i)
        w.append(unit-1)
    return w
    pass