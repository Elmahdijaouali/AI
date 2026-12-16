"""
  do simple tests 
"""


from stats import Stats


stats = Stats()
arr = [1, 2, 3, 4, 5 ,4, 4, 5, 6, 7, 8, 9, 10 , 1000000 ]
mean_value = stats.mean(arr)
median_value = stats.median(arr)
mode_value = stats.mode(arr)
variance_value = stats.variance(arr)
std_value = stats.std(arr)
correlation_value = stats.correlation(arr, arr)
z_scores = stats.z_score(arr)
describe_value = stats.describe(arr)
detect_outliers = stats.detect_outliers(arr)

print(f"The mean of {arr} is {mean_value}")
print("===============================================================")

print(f"The median of {arr} is {median_value}")
print("===============================================================")

print(f"The mode of {arr} is {mode_value}")
print("===============================================================")

print(f"The variance of {arr} is {variance_value}")
print("===============================================================")

print(f"The standard deviation of {arr} is {std_value}")
print("===============================================================")

print(f"The correlation of {arr} with itself is {correlation_value}")
print("===============================================================")

print(f"The z-scores of {arr} are {z_scores}")
print("===============================================================")

print(f"The description of {arr} is {describe_value}")
print("===============================================================")

print(f"The outliers in {arr} are {detect_outliers}")
