from dataclasses import dataclass
from enum import Enum
import uuid

# 1. Перелічуваний тип
class ListingType(Enum):
    RENT = "Оренда"
    SALE = "Продаж"

# 2. Структура даних
@dataclass
class Client:
    name: str
    phone: str
    email: str

# 3. Базовий клас
class Property:
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType):
        self._id = str(uuid.uuid4())[:8]
        self.title = title
        self.price = price  
        self.area = area
        self.client = client
        self.listing_type = listing_type

    @property
    def property_id(self):
        return self._id

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if value < 0:
            raise ValueError("Ціна нерухомості не може бути від'ємною!")
        self._price = value

    # Метод, який буде поліморфно перевизначено
    def get_info(self) -> str:
        return f"[{self._id}] {self.title} | Standard | Ціна: {self.price} грн"

# 4. Класи нащадки (Наслідування та Поліморфізм)
class Apartment(Property):
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType, floor: int):
        super().__init__(title, price, area, client, listing_type)
        self.floor = floor

    def get_info(self) -> str:
        return f"[{self.property_id}] {self.title} | Квартира (Поверх: {self.floor}) | Ціна: {self.price} грн"

class CommercialSpace(Property):
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType, business_type: str):
        super().__init__(title, price, area, client, listing_type)
        self.business_type = business_type

    def get_info(self) -> str:
        return f"[{self.property_id}] {self.title} | Комерція ({self.business_type}) | Ціна: {self.price} грн"

class House(Property):
    def __init__(self, title: str, price: float, area: float, client: Client, listing_type: ListingType, floors: int):
        super().__init__(title, price, area, client, listing_type)
        self.floors = floors

    def get_info(self) -> str:
        return f"[{self.property_id}] {self.title} | Будинок (Поверхів: {self.floors}) | Ціна: {self.price} грн"

# 5. Клас-менеджер (Композиція)
# Реалізує відношення "МАЄ" (HAS-A): агентство володіє захищеною колекцією об'єктів нерухомості.
class Agency:
    def __init__(self, name: str):
        self.name = name
        self._properties = [] 
        
    def add_property(self, prop: Property):
        self._properties.append(prop)
        print(f"Успішно додано: {prop.get_info()}")

    def show_all(self):
        print("\nВсі зареєстровані об'єкти")
        for p in self._properties:
            print(p.get_info())

# Блок демонстрації
if __name__ == "__main__":
    try:
        # Створення об'єктів з використанням Еnum
        sample_client = Client("Олексій", "+380991234567", "alex@email.com")
        
        # Ініціалізація менеджера
        agency = Agency("Comfort Real Estate")

        # Створення об'єктів різних типів
        p1 = Apartment("2-кімнатна на Подолі", 25000, 65.0, sample_client, ListingType.RENT, floor=4)
        p2 = CommercialSpace("Офіс у центрі", 1500000, 120.0, sample_client, ListingType.SALE, business_type="Коворкінг")
        p3 = House("Таунхаус під Києвом", 3500000, 180.0, sample_client, ListingType.SALE, floors=2)

        # Демонстрація поліморфізму через композицію
        agency.add_property(p1)
        agency.add_property(p2)
        agency.add_property(p3)
        agency.show_all()

        # Тест валідації (архітектурний краш-тест)
        print("\n--- Запуск архітектурного краш-тесту ---")
        invalid_prop = Apartment("Помилкова квартира", -5000, 40.0, sample_client, ListingType.RENT, floor=1)
        agency.add_property(invalid_prop)

    except ValueError as e:
        print(f"Помилка: {e}")