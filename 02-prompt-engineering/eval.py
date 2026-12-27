# AI Engineering Course - Video 2: Prompt Engineering in Code
# pip install openai pydantic ; set OPENAI_API_KEY and MODEL

from classify import classify

TEST_SET = [
    ("I was billed again after cancelling.", "billing"),
    ("The app crashes when I upload a file.", "technical"),
    ("How do I change my email address?", "account"),
    ("Could you support exporting to PDF?", "feature_request"),
]

correct = 0
for text, expected in TEST_SET:
    got = classify(text).category
    correct += got == expected
    if got != expected:
        print(f"MISS: {text!r} -> {got} (expected {expected})")

print(f"Accuracy: {correct}/{len(TEST_SET)}")
