from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    @abstractmethod
    def apply_discount(self, amount):
        pass


class NoDiscount(DiscountStrategy):
    def apply_discount(self, amount):
        return amount


class RegularDiscount(DiscountStrategy):                        
    def apply_discount(self, amount):
        return amount * 0.95


class LoyalDiscount(DiscountStrategy):
    def apply_discount(self, amount):
        return amount * 0.90


class VipDiscount(DiscountStrategy):
    def apply_discount(self, amount):
        return amount * 0.80


class BirthdayDiscount(DiscountStrategy):
    def apply_discount(self, amount):
        return amount * 0.85


class PromoCodeDiscount(DiscountStrategy):
    def __init__(self, discount_amount):
        self.discount_amount = discount_amount

    def apply_discount(self, amount):
        total_amount = amount - self.discount_amount
        if total_amount < 0:
            return 0
        return total_amount


class Order:
    def __init__(self, amount, discount_strategy=None):
        self.amount = amount
        self.discount_strategy = discount_strategy or NoDiscount()

    def calculate_total(self):
        return self.discount_strategy.apply_discount(self.amount)


base_price = 1000

order_regular = Order(base_price, RegularDiscount())
print(f'Обычная скидка (5%): {order_regular.calculate_total()}')

order_loyal = Order(base_price, LoyalDiscount())
print(f'Постоянный клиент (10%): {order_loyal.calculate_total()}')

order_vip = Order(base_price, VipDiscount())
print(f'VIP (20%): {order_vip.calculate_total()}')

order_birthday = Order(base_price, BirthdayDiscount())
print(f'День рождения (15%): {order_birthday.calculate_total()}')

order_promo = Order(base_price, PromoCodeDiscount(discount_amount=300))
print(f'Промокод (-300): {order_promo.calculate_total()}')
