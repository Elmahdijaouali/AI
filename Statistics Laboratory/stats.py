"""
    this is the implementation of the stats module
"""
from cmath import sqrt
from collections import Counter

from typeguard import value

class Stats:
    """
        this is the implementation of the stats class
    """
    def __init__(self):
        pass

    # the mean function calculates the average of a list of numbers
    def mean(self, numbers: list) -> float:
        return sum(numbers) / len(numbers) if numbers else 0


    # the median function calculates the median of a list of numbers
    def median(self, numbers: list) -> float:
        sorted_numbers = sorted(numbers)
        n = len(sorted_numbers)
        if n == 0:
            return 0
        mid = n // 2
        if n % 2 == 0:
            return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2
        else:
            return sorted_numbers[mid]

        
    # the mode function calculates the mode 
    def mode(self, numbers: list) -> float:
       
        if not numbers:
            return 0
        count = Counter(numbers)

        max_count = max(count.values())
        modes = [k for k, v in count.items() if v == max_count]
        return modes[0] if len(modes) == 1 else modes

    # the variance function calculates the variance
    def variance(self, numbers: list) -> float:
        if not numbers:
            return 0
        mean_value = self.mean(numbers)
        variance = sum((x - mean_value) ** 2 for x in numbers) / len(numbers)
        return variance

    # the std function calculates the standard deviation
    def std(self, numbers: list) -> float:
        return sqrt(self.variance(numbers))

    # the covariance function calculates the covariance between two lists of numbers
    def covariance(self, x: list, y: list) -> float:
        if len(x) != len(y) or not x or not y:
            return 0
        
        mean_x = self.mean(x)
        mean_y = self.mean(y)
        covariance = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(len(x))) / len(x)
        return covariance
    

    # the correlation function calculates the correlation coefficient between two lists of numbers
    def correlation(self, x: list, y: list) -> float:
        if len(x) != len(y) or not x or not y:
            return 0
        
        std_x = self.std(x)
        std_y = self.std(y)
        covariance = self.covariance(x, y)
        
        if std_x == 0 or std_y == 0:
            return 0
        
        correlation = covariance / (std_x * std_y)
        return correlation

    # the z_score function calculates the z-score for a list of numbers
    def z_score(self, numbers: list ) -> list:

        if not numbers:
            return 0
        
        mean_value = self.mean(numbers)
        std_value = self.std(numbers)

        if std_value == 0:
            return 0
        
        z_scores = [(value - mean_value) / std_value for value in numbers]

        return z_scores

    # the describe function returns a dictionary containing the mean, median, mode, variance, and standard deviation of a list of numbers
    def describe(self, numbers: list) -> dict:

        return  {
            "mean": self.mean(numbers),
            "median": self.median(numbers),
            "mode": self.mode(numbers),
            "variance": self.variance(numbers),
            "std": self.std(numbers)
        }
    

    # the detect_outliers function detects outliers in a list of numbers using the z-score method
    def detect_outliers(self, numbers: list) -> list:
        if not numbers:
            return []
        
        mean_value = self.mean(numbers)
        std_value = self.std(numbers)

        if std_value == 0:
            return []
        
        outliers = [value for value in numbers if  abs((value - mean_value) / std_value ) > 3 ]

        return outliers


