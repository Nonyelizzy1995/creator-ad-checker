RISKY=["cure","guaranteed","in 3 days","in 7 days","for good","delete pain","your child is dull"]

def check_ad(headline, price, url, width, height):
    warnings=[]
    if len(headline)>60: warnings.append("Headline is long; shorten it for phone screens.")
    if not price: warnings.append("No price shown; buyers may get checkout shock.")
    if not url.startswith("https://"): warnings.append("Destination link should start with https://")
    if width<1080 or height<1080: warnings.append("Image is small; use at least 1080px on the short side.")
    lower=headline.lower()
    for word in RISKY:
        if word in lower: warnings.append(f"Risky claim wording: {word!r}. Rephrase honestly.")
    return warnings
