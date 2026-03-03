text = input("Enter text: ")

print("Total Characters:", len(text))
print("Uppercase Letters:", sum(1 for c in text if c.isupper()))
print("Lowercase Letters:", sum(1 for c in text if c.islower()))