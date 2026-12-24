class Solution:
    def derivative(self, x):
        return 2 * x

    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = init

        for i in range(iterations):
            x = x - learning_rate * self.derivative(x)

        return round(x, 5)