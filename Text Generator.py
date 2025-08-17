import random

def train_markov_model(text, n=2):
    """Build a simple Markov chain model."""
    model = {}
    words = text.split()
    for i in range(len(words) - n):
        key = tuple(words[i:i+n])
        next_word = words[i+n]
        model.setdefault(key, []).append(next_word)
    return model

def generate_text(model, length=50, seed=None):
    if not model:
        return ""
    if seed is None:
        seed = random.choice(list(model.keys()))
    else:
        seed = tuple(seed.split()[:2])
    output = list(seed)
    for _ in range(length):
        key = tuple(output[-2:])
        next_words = model.get(key)
        if not next_words:
            break
        next_word = random.choice(next_words)
        output.append(next_word)
    return " ".join(output)

if __name__ == "__main__":
    # Example training text
    text = "This is a simple text generator example. It generates random text using a Markov chain model."
    model = train_markov_model(text, n=2)
    generated = generate_text(model, length=30, seed="This is")
    print("Generated text:\n", generated)
