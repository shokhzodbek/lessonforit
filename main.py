# lug'at
# a = 4
# ls = [2,5,6,"ali"]

# q = "Qoshiq"
# p = "Pichoq"
# v = "Sanchqi"
# # print(q)
# tortma = {
#     "q":"Qoshiq",
#     "p":"Pichoq",
#     "v":"Sanchqi"
# }
# print(tortma["v"])


# name = "ali"
# lastname = "Zafarov"
# age = 24
# # print(name)

# lg = {
#     "name":"ali",
#     "lastname":"Zafarov",
#     "age":24
# }

# py  ={
#     "for":"Vazifasi nimadir",
#     "if":"If ni vazifasi ....",
#     "def":"Def vazifas ...."
# }

# for i in py:
#     print(f"{i} - {py[i]}")

zavod={
    "mashinalar":{
        "car":{
            "name":"BMW",
            "model":"X7"
        }
    },
    "samalyot":{
        "name":"Boing",
        "model":"774"
 
    }
}
print(zavod["mashinalar"]['car']['name'])

def info(ism,familya,age):
    ls = {
        "ism":ism,
        "familya":familya,
        "age":age
    }
    print(ls)
    return ls

info("Ali","Zafarov",24)
