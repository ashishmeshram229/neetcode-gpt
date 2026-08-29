import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        z_norm = z - np.max(z)
        denom = np.sum(np.exp(z_norm))
        return np.round((np.exp(z_norm)/denom),4)