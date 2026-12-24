import numpy as np
from numpy.typing import NDArray

class Solution:

    def activate(self, activation, z):
        if activation == "sigmoid":
            return 1 / (1 + np.exp(-z))
        return np.maximum(0, z)

    def forward(self, x: NDArray[np.float64], w: NDArray[np.float64],
                b: float, activation: str) -> float:

        z = np.dot(x, w) + b

        ans = self.activate(activation, z)

        return round(float(ans), 5)