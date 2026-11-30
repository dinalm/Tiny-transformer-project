import train2

model = train2.load_model("local_3m.pt")

print("Tiny Transformer Chat")
print("Type 'exit' to stop.")

while True:
    question = input("You: ").strip()

    if question.lower() == "exit":
        break

    if not question:
        continue

    answer = train2.answer_many(model, [question])
    print("Tiny:", answer[question])