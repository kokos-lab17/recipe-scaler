import re


pattern = r'^\s*(\d+\s+\d+/\d+|\d+/\d+|\d+\.\d+|\d+)\s*(.*)'


def extract_scales(text):
    recipe = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue

        m = re.match(pattern, line)
        if m:
            number = m.group(1)
            rest = m.group(2)


            if " " in number and "/" in number:
                whole, frac = number.split()
                left, right = frac.split("/")
                number = float(whole) + (float(left) / float(right))

            elif "/" in number:
                left, right = number.split("/")
                number = float(left) / float(right)

            else:
                number = float(number)

            recipe.append((number, rest))
        else:
            recipe.append((None, line))

    for num, txt in recipe:
        print(f"{str(num)} | {txt}")
    return recipe


if __name__ == "__main__":
    text = """2 cups all-purpose flour
            1 1/2 tsp baking powder
            0.5 tsp salt
            3/4 cup unsalted butter, softened
            1 cup granulated sugar
            2 large eggs
            1 tsp vanilla extract
            Salt and black pepper to taste
            Fresh basil leaves for garnish"""

    extract_scales(text)
