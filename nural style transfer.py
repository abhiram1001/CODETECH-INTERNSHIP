# Simulated Neural Style Transfer (no external libraries)

def apply_style(content_image, style_image, output_image):
    # Fake style transfer: just writes a message to an output text file
    result = f"Applied style from '{style_image}' onto '{content_image}'."
    with open(output_image, "w") as f:
        f.write(result)
    return result

if __name__ == "__main__":
    content = "content.jpg"
    style = "style.jpg"
    out = "styled_result.txt"
    message = apply_style(content, style, out)
    print(message)
    print(f"Result saved in {out}")
