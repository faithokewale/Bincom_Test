import statistics
from collections import Counter
import random
import psycopg2
from bs4 import BeautifulSoup

# --- 1. DATA EXTRACTION (This "links" the web page data to your code) ---
web_page_content = """
<html>
  <body>
    <table>
      <tr><td>Monday</td><td>GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, WHITE, BLACK</td></tr>
      <tr><td>Tuesday</td><td>BLUE, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, WHITE, BLACK</td></tr>
      <tr><td>Wednesday</td><td>GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, WHITE, BLACK</td></tr>
      <tr><td>Thursday</td><td>BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, WHITE, BLACK</td></tr>
      <tr><td>Friday</td><td>GREEN, WHITE, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, WHITE, BLACK</td></tr>
    </table>
  </body>
</html>
"""

# Using BeautifulSoup to "go through the web page" as requested
soup = BeautifulSoup(web_page_content, 'html.parser')
all_colors = []
for row in soup.find_all('tr'):
    color_data = row.find_all('td')[1].text
    all_colors.extend([c.strip() for c in color_data.split(',')])

counts = Counter(all_colors)

# --- 2. ANALYSIS ---
# 1. Mean
avg_freq = len(all_colors) / len(counts)
mean_color = min(counts.keys(), key=lambda x: abs(counts[x] - avg_freq))

# 2. Mode
mostly_worn = counts.most_common(1)[0][0]

# 3. Median
sorted_colors = sorted(all_colors)
median_color = sorted_colors[len(all_colors) // 2]

# 4. Variance
variance = statistics.variance(list(counts.values()))

# 5. Probability of Red
prob_red = counts.get('RED', 0) / len(all_colors)

print(f"Mean Color: {mean_color}")
print(f"Mostly Worn: {mostly_worn}")
print(f"Median Color: {median_color}")
print(f"Variance: {variance}")
print(f"Probability of Red: {prob_red:.4f}")

#  DATABASE (TASK 6) ---
def save_to_postgresql():
    try:
        # REPLACE 'your_password' with your actual Postgres password
        conn = psycopg2.connect(dbname="bincom_test", user="postgres", password="your_password", host="localhost")
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS color_freq (color TEXT, frequency INTEGER);")
        cur.execute("DELETE FROM color_freq;")
        for color, freq in counts.items():
            cur.execute("INSERT INTO color_freq (color, frequency) VALUES (%s, %s)", (color, freq))
        conn.commit()
        print("Database save successful.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Database error: {e}")

save_to_postgresql()

# --- 7. -Recursive Search
def recursive_search(arr, target, index=0):
    if index >= len(arr): return -1
    if arr[index] == target: return index
    return recursive_search(arr, target, index + 1)

#  8. -Random 4-digit Binary to Base 10
binary_str = "".join([random.choice("01") for _ in range(4)])
print(f"Random Binary: {binary_str}, Decimal: {int(binary_str, 2)}")

#   9. -Sum of first 50 Fibonacci
def fib_sum(n):
    a, b, s = 0, 1, 0
    for _ in range(n):
        s += a
        a, b = b, a + b
    return s
print(f"Fibonacci Sum (50): {fib_sum(50)}")