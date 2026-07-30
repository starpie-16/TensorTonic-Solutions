import numpy as np

def rnn_step_backward(dh, cache):
    """
    Returns:
        dx_t: gradient wrt input x_t      (shape: D,)
        dh_prev: gradient wrt previous h (shape: H,)
        dW: gradient wrt W               (shape: H x D)
        dU: gradient wrt U               (shape: H x H)
        db: gradient wrt bias            (shape: H,)
    """
    # Write code here
    x_t, h_prev, h_t, W, U, b = [np.array(x) for x in cache]
    

    dz_t = dh * (1 - h_t**2)

    db = dz_t

    dW = np.outer(dz_t, x_t)

    dU = np.outer(dz_t, h_prev)

    dx_t = W.T @ dz_t

    dh_prev = U.T @ dz_t

    return dx_t, dh_prev, dW, dU, db
    

    
    pass
