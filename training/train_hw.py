import sys
import train2
import my_data

# Replace the original dataset
train2.gen2.sample = lambda rng, *args, **kwargs: my_data.sample(rng)

# Training settings
minutes = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
out_pt = "my_pc_model.pt"

# Smaller Transformer for CPU training
cfg = train2.Cfg(D=64, L=3, H=4, HID=128)

# Train and export
model = train2.train(
    minutes,
    out_pt,
    cfg=cfg,
    bs=32,
    log_every=100
)

train2.export(model, "my_pc_tiny.bin")

# Seen and unseen questions
test_questions = [
    "What is a variable?",
    "What is a list?",
    "What does print do?",
    "Can you explain variables?",
    "Describe a Python list.",
    "How can I display output?",
    "What is the capital of Mars?"
]

print("\nModel testing\n")

for q, a in train2.answer_many(model, test_questions).items():
    print(f"Q: {q}\nA: {a}\n")