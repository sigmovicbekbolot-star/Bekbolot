# def greet(name):
#     print(f"привет, {name}")

# greet("Bekbolot")




# def кобойтуу(a,b):
#     return a * b

# result=кобойтуу(5,8)

# print(result)







# s = input("ундуу тамгаларды эсептоо:").lower()
# vowels = "оуэяюеы"
# count = 0

# for char in s:
#     if char in vowels:
#         count += 1
# print("баш тамгалар" , count)





# сандар ={1,1,2,2,3,3,3,2,2,1,1,1,3,3,3,3,3,2,3,1,2,1}
# print(сандар)















# def имя функции():
#     # тело функции


# def hello(name):
#     print("привет", {name})


# hello("alina")

# def plus(a, b):
#     return a + b

# result = plus(1,2)
# print(result)


# def greet(name = "гость"):
#     print(f"привет , {name}")

# greet()
# greet("alina")


#*args - собирает любое колличество аргументов Кортежа

# def total(*numbers):
#     print(numbers)

# total(1,2,3,4,5,5,5)

# def total(*numbers):
#     return sum(numbers)

# print(total(10,20,30))

#**kwargs - собирает любые Именованные аргументы в словарь

# def info(**data):
#     print(data)

# info(name = "Asel", age=20, country = "KG")

# square = lambda x: x * x

# print(square(5))


# def check_password(password):
#     return len(password) >= 8

# user_input = input("Введите пароль :")
# if check_password(user_input):
#     print("пароль надежный")
# else:
#     print("парoль слишком короткий")



# def delivery_cost(*prices):
#     return sum(prices) + 300* 3

# print(delivery_cost(2000, 2000, 75000))


# def create_text(**info):
#     text = "Здравствуйте"
#     if "name" in info:
#         text += f"{info['name']}"
#     else:
#         text += "!"

#     if "city" in info:
#         text += f"мы видим, что вы из города {info['city']}"
    
#     return text

# print(create_text(name="alina", city="bishkek"))
# print(create_text(name="nurdoolot", city="osh"))


# users = [('azamat', 17), ('diana', 20), ('aibek', 19)]

# users_sorted = sorted(users, key= lambda user:user[1])
# print(users_sorted)












# def translate(lang = "ru"):
#     if lang == "ru":
#         return "привет"
#     elif lang == "en":
#         return "hello"
#     elif lang == "kg":
#         return "салам "
#     else:
#         return "язык не поддерживается"
    

# print(translate("ru"))
# print(translate("en")) 
# print(translate("kg"))  














