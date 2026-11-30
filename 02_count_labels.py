from collections import Counter

label_counts = Counter()
character_totals = Counter()
unique_messages = set()

with open("SMSSpamCollection", encoding="utf-8") as file:
    for line in file:
        label, message = line.split("\t", 1)
        unique_messages.add(message.rstrip("\n"))
        label_counts[label] += 1
        character_totals[label] += len(message.rstrip("\n"))

print("Spam:", label_counts["spam"])
print("Legitimate:", label_counts["ham"])

total = label_counts["spam"] + label_counts["ham"]
spam_share = label_counts["spam"] / total

print(f"Spam share: {spam_share:.1%}")

baseline_accuracy=1-spam_share

print(f"Baseline accuracy: {baseline_accuracy:.1%}")

for label in ("spam", "ham"):
    average = character_totals[label] / label_counts[label]
    print(f"{label} average length: {average:.1f} characters")

print("Unique message texts:", len(unique_messages))
print("Extra copies:", total - len(unique_messages))
