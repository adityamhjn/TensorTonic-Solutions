import numpy as np

def tanh(x: list) -> np.ndarray:
    x=np.asarray(x)
    return (np.exp(x)-np.exp(-x))/(np.exp(x)+np.exp(-x))
    # Write code here
    pass