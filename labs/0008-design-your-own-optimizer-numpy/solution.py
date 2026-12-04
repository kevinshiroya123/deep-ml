import numpy as np


def optimizer_step(param, grad, state, lr):
    beta1 = 0.9
    beta2 = 0.999
    epsilon = 1e-8

    if "m" not in state:
        state["m"] = np.zeros_like(param)
        state["v"] = np.zeros_like(param)
        state["step"] = 0

    state["step"] += 1
    t = state["step"]

    state["m"] = (
        beta1 * state["m"] + (1 - beta1) * grad
    )
    state["v"] = (
        beta2 * state["v"] + (1 - beta2) * grad ** 2
    )

    m_hat = state["m"] / (1 - beta1 ** t)
    v_hat = state["v"] / (1 - beta2 ** t)

    new_param = param - lr * m_hat / (
        np.sqrt(v_hat) + epsilon
    )

    return new_param, state