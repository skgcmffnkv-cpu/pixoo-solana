import requests
from PIL import Image, ImageDraw

base = "https://coingecko.com"
price_url = f"{base}/simple/price?ids=solana&vs_currencies=eur&include_24hr_change=true"
data = requests.get(price_url, timeout=15).json()["solana"]
price = data["eur"]
change = data["eur_24h_change"]

chart_url = f"{base}/coins/solana/market_chart?vs_currency=eur&days=1"
history = [p[1] for p in requests.get(chart_url, timeout=15).json()["prices"]]

img = Image.new("RGB", (64, 64), (0, 0, 0))
draw = ImageDraw.Draw(img)

is_up = change >= 0
trend_color = (20, 241, 149) if is_up else (255, 65, 85)
fill_color = (6, 65, 40) if is_up else (65, 15, 22)

draw.line([(3, 4), (10, 4)], fill=(20, 241, 149), width=1)
draw.line([(2, 6), (9, 6)], fill=(153, 69, 255), width=1)
draw.line([(3, 8), (10, 8)], fill=(20, 241, 149), width=1)
draw.text((14, 2), "SOL", fill=(180, 180, 190))

draw.text((3, 14), f"{price:.2f}E", fill=(255, 255, 255))
sign = "+" if is_up else ""
draw.text((3, 25), f"{sign}{change:.1f}%", fill=trend_color)

if len(history) > 1:
    min_p, max_p = min(history), max(history)
    span = max_p - min_p if max_p != min_p else 1
    points = [
        (int((i / (len(history) - 1)) * 61) + 1, 61 - int(((v - min_p) / span) * 22))
        for i, v in enumerate(history)
    ]
    draw.polygon([(points[0][0], 63)] + points + [(points[-1][0], 63)], fill=fill_color)
    draw.line(points, fill=trend_color, width=1)

img.save("solana.gif", format="GIF")
