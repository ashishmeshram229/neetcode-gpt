class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = init
        for i in range(iterations):
            fdashx = 2*x
            x = x- learning_rate*fdashx
        return round(x , 5)
        
