class Product:
    def __init__(self, name, description, item_num, manu, price):
        self.name = name
        self.description = description
        self.item_num: item_num
        self.manu = manu
        self.price = price

    def get_summary(self):
        return f"{self.name} - ${self.price:.2f}"

class Book(Product):
    def __init__(self, name, description, item_num, manu, price, author, fav_quote, pages):
         
        super().__init__(name, description, item_num, manu, price)
        self.author = author
        self.fav_quote = fav_quote
        self.pages = pages
         
    def get_summary(self):
        return f"{self.name} by {self.author} - {self.pages} pages - ${self.price:.2f}"

    def show_best_quote(self):
        return f" Most Memorable quote: {self.fav_quote}"



garden_shovel = Product("Garden Shovel", "blah blha blah", "GH20", "Gardenna Inc", 19.99)
vindication = Book("Vindication for the rights of Women", "Feminist Book", "BGMW", "Penguin", 39.99, "Mary Wollstonecraft", "It is Justice, not charity that is wanting in the world", 907)

print(garden_shovel.get_summary())
print(vindication.get_summary())
print(vindication.show_best_quote())

