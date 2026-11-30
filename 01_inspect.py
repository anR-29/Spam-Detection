from collections import Counter

label_counts = Counter()

with open("SMSSpamCollection", encoding="utf-8") as file:
    for line in file:
        label, message = line.split("\t", 1)
        label_counts[label] += 1

print("Spam:", label_counts["spam"])
print("Legitimate:", label_counts["ham"])
