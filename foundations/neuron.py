import numpy as np
from numpy.typing import NDArray


class Solution:
    def forward(self, x: NDArray[np.float64], w: NDArray[np.float64], b: float, activation: str) -> float:
        pre_activation = x.T@w+b
        if activation == "sigmoid" :
            post_activation = 1/(1+np.exp(-pre_activation))
        elif activation == "relu" :
            post_activation = np.maximum(0 ,pre_activation)
        else:
            print("erro")

        return np.round(post_activation,5)
