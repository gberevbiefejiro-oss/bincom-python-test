import re, statistics, random
from collections import Counter


with open("python_class_question.html", "r", encoding="utf-8") as file:
  html_content = file.read()

td_contents = re.findall(r"<td>(.*?)</td>", html_content, re.DOTALL)

raw_colours = td_contents[1::2]

colours = []

for row in raw_colours:
    parts = row.split(",")

    for part in parts:
        cleaned = part.strip().upper()
        if cleaned:
            colours.append(cleaned)

spelling_error = {
    "BLEW": "BLUE",
    "ARSH": "ASH",
}

cleaned_colours = []

for colour in colours:
    if colour in spelling_error:
        cleaned_colours.append(spelling_error[colour])
    else:
        cleaned_colours.append(colour)

# count frequency of each colour 
colour_counts = Counter(cleaned_colours)
print(colour_counts)

# Q1: Mean colour 
counts = list(colour_counts.values())
mean_freq = statistics.mean(counts)
mean_colour = min(colour_counts, key=lambda c: abs(colour_counts[c] - mean_freq))
print(f"Mean frequency: {mean_freq:.2f} -> Closest colour: {mean_colour}")

# Q2: Mode 
most_worn = colour_counts.most_common(1)[0]
print(f"Most worn (Mode): {most_worn[0]} ({most_worn[1]} times)")

# Q3: Median colour (from sorted full list)
sorted_colours = sorted(cleaned_colours)
median_index = len(sorted_colours) // 2
print(f"Median colour: {sorted_colours[median_index]}")

# Q4: Variance of colour frequencies
variance = statistics.variance(counts)
print(f"Variance: {variance:.2f}")

# Q5: Probability of picking RED
red_count = colour_counts.get("RED", 0)
prob_red = red_count / len(cleaned_colours)
print(f"Probability of RED: {prob_red:.4f}({prob_red * 100:.2f}%)")

#Q7
def recursive_search(arr, target, index=0):
  if index >= len(arr):
    return -1  
  if arr[index] == target:
    return index  
  return recursive_search(arr, target, index + 1)

numbers = [3, 8, 12, 5, 19, 24, 7]
try:
    target = int(input("Enter a number to search for: "))
    result = recursive_search(numbers, target)
    print(
       f"Found at index {result}" if result != -1 else "Number not found in list."
       )
except ValueError:
   print("input must be an integer")


# Q8 Generate 4 random '0's and '1's
binary_str = "".join(random.choice(["0", "1"]) for _ in range(4))

# Convert base 2 string to base 10 integer
decimal_val = int(binary_str, 2)
print(f"Binary: {binary_str} -> Base 10: {decimal_val}")

#Q9
def sum_fibonacci(n):
  a, b = 0, 1
  total = 0
  for _ in range(n):
    total += a
    a, b = b, a + b
  return total

print(f"Sum of first 50 Fibonacci numbers: {sum_fibonacci(50)}")


