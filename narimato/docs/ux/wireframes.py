"""Draws wireframes.svg. Run: python3 docs/ux/wireframes.py"""
import pathlib

W, H, GAP = 375, 667, 60
frames = []

def text(x, y, s, size=17, anchor="start", weight=400, fill="#1c1c1e"):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}">{s}</text>'

def box(x, y, w, h, fill="#e5e5ea", r=12, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'

def button(x, y, w, label, primary=False, h=50):
    return box(x, y, w, h, "#1c1c1e" if primary else "#e5e5ea") + text(x + w / 2, y + h / 2 + 6, label, anchor="middle", weight=600, fill="#fff" if primary else "#1c1c1e")

def preview(y, h, label="SVG preview"):
    return box(16, y, W - 32, h, "#f2f2f7", stroke="#c7c7cc") + text(W / 2, y + h / 2 + 6, label, anchor="middle", fill="#8e8e93")

def segmented(y, items, chosen, label):
    out = text(16, y - 8, label, 13, fill="#6c6c70") + box(16, y, W - 32, 34, r=9)
    w = (W - 36) / len(items)
    for i, item in enumerate(items):
        if i == chosen:
            out += box(18 + i * w, y + 2, w, 30, "#fff", 7)
        out += text(18 + i * w + w / 2, y + 22, item, 14, "middle")
    return out

def nav(title, left="", right=""):
    return text(16, 42, left) + text(W / 2, 42, title, anchor="middle", weight=600) + text(W - 16, 42, right, anchor="end") + f'<path d="M0 60H{W}" stroke="#e5e5ea"/>'

def frame(name, body):
    frames.append((name, body))

bottom = button(16, 535, W - 32, "Choose photo", True) + button(16, 595, W - 32, "Take photo")

frame("S1 Library, first launch", nav("Library", right="About") + f'<circle cx="{W / 2}" cy="235" r="90" fill="#e5e5ea" stroke="#c7c7cc"/>' + text(W / 2, 241, "Narimato", anchor="middle", fill="#6c6c70")
      + text(W / 2, 370, "Hi, I'm Narimato.", 22, "middle", 700) + text(W / 2, 405, "Give me a photo and I'll turn it into vectors.", 16, "middle", fill="#6c6c70") + text(W / 2, 428, "It stays on your iPhone.", 16, "middle", fill="#6c6c70") + bottom)

grid = "".join(box(16 + c * 117, 76 + r * 138, 109, 109) + text(16 + c * 117 + 54, 76 + r * 138 + 126, name, 12, "middle")
               for r, row in enumerate((("Cans", "Door 303", "Props"), ("Black cat", "Shoes", "Leaf"), ("20261213…", "Sign", "Boot"))) for c, name in enumerate(row))
frame("S1 Library", nav("Library", "Select", "About") + grid + bottom)

frame("S4 Converting", nav("New", "Cancel") + preview(76, 330, "Your photo") + text(W / 2, 450, "Tracing…", 17, "middle", 600)
      + box(48, 468, W - 96, 6, r=3) + box(48, 468, 170, 6, "#1c1c1e", 3) + text(W / 2, 505, "Still working. Large photos take longer.", 13, "middle", fill="#6c6c70"))

controls = (segmented(398, ["SVG", "Original"], 0, "Show") + segmented(456, ["4", "8", "Full"], 1, "Colours")
            + segmented(514, ["Simple", "Medium", "Fine"], 2, "Detail") + text(16, 578, "Subject only", 16) + box(308, 561, 51, 31, "#34c759", 16) + box(330, 563, 27, 27, "#fff", 14))
share = button(16, 604, 168, "Copy") + button(191, 604, 168, "Share", True)
frame("S4 Result", nav("New", right="Done") + preview(72, 270) + text(W / 2, 364, "354 shapes, 412 KB, 8 layers", 13, "middle", fill="#6c6c70") + controls + share)

frame("S4 Failed", nav("New", "Close") + text(W / 2, 280, "Too detailed", 22, "middle", 700)
      + text(W / 2, 316, "This picture is too detailed", 16, "middle", fill="#6c6c70") + text(W / 2, 338, "at this level.", 16, "middle", fill="#6c6c70")
      + button(64, 380, W - 128, "Use a simpler level", True) + button(64, 440, W - 128, "Choose another photo"))

frame("S5 Saved file", nav("Cans", "Library", "Rename") + preview(76, 420) + text(W / 2, 520, "122 shapes, 218 KB", 13, "middle", fill="#6c6c70")
      + button(16, 545, 168, "Move") + button(191, 545, 168, "Delete") + button(16, 605, W - 32, "Share", True))

rows = "".join(box(16, 90 + i * 62, W - 32, 52) + text(32, 122 + i * 62, label) + text(W - 32, 122 + i * 62, "›", 22, "end")
               for i, label in enumerate(("Privacy policy", "Support", "Licences")))
frame("S7 About", nav("About", "Library") + rows + text(W / 2, 320, "Version 1.0 (engine 0.1)", 13, "middle", fill="#6c6c70"))

frame("S8 Share entry", box(0, 0, W, H, "#d1d1d6", 0) + box(0, 250, W, H - 250, "#fff", 24) + text(W / 2, 295, "narimato.com", anchor="middle", weight=600)
      + preview(320, 180, "The shared photo") + text(W / 2, 540, "Saved.", 17, "middle", 600) + text(W / 2, 566, "Open the app to convert it.", 16, "middle") + button(16, 600, W - 32, "Done", True))

big = lambda y, s: text(16, y, s, 36, weight=600)
frame("S4 Result, largest text", nav("New", right="Done") + preview(72, 200) + big(322, "Colours") + button(16, 340, W - 32, "4") + button(16, 396, W - 32, "8 ✓", True)
      + button(16, 452, W - 32, "Full") + big(550, "Detail") + button(16, 568, W - 32, "Simple") + button(16, 624, W - 32, "Medium")
      + text(W - 16, 530, "scrolls ↓", 13, "end", fill="#6c6c70"))

cols = 5
width, height = cols * W + (cols + 1) * GAP, 2 * H + 3 * GAP + 40
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width // 2}" height="{height // 2}" font-family="-apple-system, Helvetica, Arial, sans-serif">',
       f'<rect width="{width}" height="{height}" fill="#fafafa"/>']
for i, (name, body) in enumerate(frames):
    x, y = GAP + (i % cols) * (W + GAP), GAP + (i // cols) * (H + GAP + 20)
    out.append(f'<g transform="translate({x} {y})">{text(0, -14, name, 24, weight=700)}<clipPath id="c{i}"><rect width="{W}" height="{H}" rx="24"/></clipPath>'
               f'<g clip-path="url(#c{i})"><rect width="{W}" height="{H}" fill="#fff"/>{body}</g><rect width="{W}" height="{H}" rx="24" fill="none" stroke="#8e8e93" stroke-width="2"/></g>')
pathlib.Path(__file__).with_name("wireframes.svg").write_text("\n".join(out + ["</svg>", ""]))
print(len(frames), "frames")
