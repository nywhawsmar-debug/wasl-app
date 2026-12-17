"""أيقونة مؤقتة لوصل: بيت بسيط بباب علامة صح وخلفه ثلاث خطوط سرعة."""
from PIL import Image, ImageDraw

PURPLE = (61, 39, 99)
WHITE = (255, 255, 255)
STREAKS = [(250, 181, 25), (34, 166, 200), (226, 18, 74)]


def draw_icon(size, path, pad=0.0):
    s = 4 * size  # رسم بدقة أعلى ثم تصغير للنعومة
    img = Image.new("RGB", (s, s), PURPLE)
    d = ImageDraw.Draw(img)
    u = s * (1 - 2 * pad) / 100
    ox = oy = s * pad

    def p(x, y):
        return (ox + x * u, oy + y * u)

    # خطوط السرعة على اليسار (خلف البيت)
    for i, c in enumerate(STREAKS):
        y = 52 + i * 9
        d.rounded_rectangle([p(14 + i * 4, y), p(40, y + 5)], radius=2.5 * u, fill=c)

    # البيت
    d.polygon([p(42, 44), p(64, 24), p(86, 44)], fill=WHITE)
    d.rectangle([p(47, 43), p(81, 78)], fill=WHITE)
    # الباب بعلامة صح
    d.line([p(56, 61), p(62, 68), p(73, 54)], fill=PURPLE, width=int(5 * u), joint="curve")

    img.resize((size, size), Image.LANCZOS).save(path)


draw_icon(192, "icons/icon-192.png")
draw_icon(512, "icons/icon-512.png")
draw_icon(512, "icons/icon-maskable-512.png", pad=0.1)
draw_icon(180, "icons/apple-touch-icon.png")
