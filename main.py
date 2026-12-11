sentence = "By the end of 2027, humans will still build better everyday apps, because agents can write code but they can't tell when a button just feels wrong."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
print(sentence)
