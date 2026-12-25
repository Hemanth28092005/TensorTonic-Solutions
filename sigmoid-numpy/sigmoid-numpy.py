import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    x_arr = np.asarray(x, dtype=float)
    result = 1/(1+np.exp(-x_arr))

    if result.ndim == 0:
        return float(result)
    return result
    
    pass