import numpy as np
from numpy.typing import NDArray

class Solution:
    def solve1(self, x):
        return 1 / (1 + np.exp(-x))

    def solve2(self, x):
        return np.maximum(0, x)

    def sigmoid(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        return np.round(self.solve1(z), 5)

    def relu(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        return self.solve2(z)