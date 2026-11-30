import train2

model = train2.load_model("my_pc_model.pt")

print("Python Q&A Assistant")
print("Type 'exit' to stop.")

while True:
    question = input("You: ").strip()

    if question.lower() == "exit":
        break

    if not question:
        continue

    answer = train2.answer_many(model, [question])
    print("Model:", answer[question])