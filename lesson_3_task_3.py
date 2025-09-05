from adress import Adress
from mailing import Mailing

adress1 = Adress("123123", "Саратов", "Ленина", "55", "10")
adress2 = Adress("123 123", "Москва", "Строителей", "345", "77")
mailing1 = Mailing(adress1, adress2, 356, "123456")

print(mailing1)
