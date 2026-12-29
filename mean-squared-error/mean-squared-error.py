import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    y_true=np.asarray(y_true, dtype=float)
    y_pred=np.asarray(y_pred, dtype = float)
    errors= y_pred-y_true
    sqe= errors**2
    mse=np.mean(sqe)
    return mse