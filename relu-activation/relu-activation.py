import numpy as np

def relu(x) -> np.ndarray:
    
    # Write code here
    a= np.asarray(x)
    return np.maximum(0,a)