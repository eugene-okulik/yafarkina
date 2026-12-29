import math as m


PACKAGING_PRICE = 150


class Flower:
    def __init__(self, name, color, vase_life, stem_length, price):
        self.name = name
        self.color = color
        self.vase_life = vase_life
        self.stem_length = stem_length
        self.price = price

    def __repr__(self):
        return f"{self.name} ({self.color}, {self.vase_life} дн., {self.stem_length} см, {self.price} руб.)"


class Rose(Flower):
    def __init__(self, name, color, vase_life, stem_length, price, rose_type):
        super().__init__(name, color, vase_life, stem_length, price)
        self.rose_type = rose_type
# чайно-гибридные (10–14 дней), кустовые (7–10 дней), пионовидные (5–10 дней)


class Peony(Flower):
    def __init__(self, name, color, vase_life, stem_length, price, bloom_form):
        super().__init__(name, color, vase_life, stem_length, price)
        self.bloom_form = bloom_form
# простой, полумахровый, махровый, японский, анемоновидный


class Chrysanthemum(Flower):
    def __init__(self, name, color, vase_life, stem_length, price, cultivation_type):
        super().__init__(name, color, vase_life, stem_length, price)
        self.cultivation_type = cultivation_type
# садовые, комнатные


class Bouquet:
    def __init__(self, flowers):
        self.flowers = list(flowers)

    def get_bouquet_price(self):
        bouquet_price = sum((flower.price for flower in self.flowers), start=PACKAGING_PRICE)
        return bouquet_price

    def get_avg_vase_life(self):
        total_vase_life = sum(flower.vase_life for flower in self.flowers)
        count_flowers = len(self.flowers)
        avg_vase_life = m.floor(total_vase_life / count_flowers)
        return avg_vase_life

    def sorted_vase_life(self):
        sorted_vase_life = sorted(self.flowers, key=lambda flower: flower.vase_life)
        return sorted_vase_life

    def sorted_color(self):
        sorted_color = sorted(self.flowers, key=lambda flower: flower.color)
        return sorted_color

    def sorted_stem_length(self):
        sorted_stem_length = sorted(self.flowers, key=lambda flower: flower.stem_length)
        return sorted_stem_length

    def sorted_price(self):
        sorted_price = sorted(self.flowers, key=lambda flower: flower.price)
        return sorted_price

    def find_by_vase_life(self, target_vase_life):
        matched_flowers_by_vase_life = []
        for flower in self.flowers:
            if flower.vase_life <= target_vase_life:
                matched_flowers_by_vase_life.append(flower)
        return matched_flowers_by_vase_life

    def find_by_color(self, target_color):
        matched_flowers_by_color = []
        for flower in self.flowers:
            if flower.color == target_color:
                matched_flowers_by_color.append(flower)
        return matched_flowers_by_color


bouquet = Bouquet([
    Rose("Роза", "Красный", 7, 60, 250, "Чайно-гибридная"),
    Peony("Пион", "Розовый", 5, 50, 350, "Махровый"),
    Chrysanthemum("Хризантема", "Белый", 14, 70, 200, "Кустовая"),
])

print("Стоимость букета:", bouquet.get_bouquet_price(), "руб.")
print("Среднее время увядания:", bouquet.get_avg_vase_life(), "дн.")

print("Сортировка по свежести:", bouquet.sorted_vase_life())
print("Сортировка по цвету:", bouquet.sorted_color())
print("Сортировка по длине стебля:", bouquet.sorted_stem_length())
print("Сортировка по цене:", bouquet.sorted_price())

print("Цветы со сроком жизни <= 10 дн.:", bouquet.find_by_vase_life(10))
print("Цветы красного цвета:", bouquet.find_by_color("Красный"))
