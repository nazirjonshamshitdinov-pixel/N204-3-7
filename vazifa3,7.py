import os 
os.system("cls")


# 1 - masala
# def suz(matn):
#     suzlar = matn.split()
#     sanoq = {}
#     for soz in suzlar:
#         if soz in sanoq:
#             sanoq[soz]+=1
#         else:
#             sanoq[soz] = 1
#     n = sorted(sanoq.items(),key = lambda x: x[1],reverse=True)
#     for soz ,soni in n[:3]:
#         print(soz,end=" ")        
    
# matn = "olma nok olma gilos olma nok shaftoli"
# suz(matn)
    
    
    
    
    
    
    # 2 - masala
# def urta(s):
#     for ism, fanlar in s.items():
#         orta = sum(fanlar.values()) / len(fanlar)
#         print(f"{ism}:{orta}")
# s = {
#   "Ali": {"math": 90, "en": 80},
#   "Vali": {"math": 70, "en": 85}
# }
# urta(s)





# 3 - masala
# ombor = [
#     {"mahsulot": "olma", "miqdor": 5},
#     {"mahsulot": "nok", "miqdor": 9},
#     {"mahsulot": "shaftoli", "miqdor": 7},
#     {"mahsulot": "anor", "miqdor": 4},
#     {"mahsulot": "banan", "miqdor": 6},
#     {"mahsulot": "uzum", "miqdor": 8},
#     {"mahsulot": "gilos", "miqdor": 2},
#     {"mahsulot": "tarvuz", "miqdor": 1},
#     {"mahsulot": "qovun", "miqdor": 3},
#     {"mahsulot": "limon", "miqdor": 5}
# ]

# def ombor1(ombor):
#     jami = 0
#     for i in ombor:
#         jami+=i["miqdor"]
#     ombor.sort(key = lambda x: x["miqdor"])
#     print("mahsulotlar miqdori: ",jami)
#     print("eng kam 3 mahsulot: ",
#         ombor[0]["mahsulot"], ",",
#         ombor[1]["mahsulot"], ",",
#         ombor[2]["mahsulot"])
# ombor1(ombor)






# 4 - masala
# def t(d):
#     saralangan = sorted(d.items(), key = lambda x: x[1])
#     for k , v in saralangan:
#         print(k)
# d = {
#     "t": 3,
#     "p": 1,
#     "y": 2,
#     "o": 5,
#     "h": 4,
#     "n": 6,
# }
# t(d)





# 5 - masala
# def takror(list):
#     yangi = []
#     for i in list:
#         if i != "" and i not in yangi:
#             yangi.append(i)
#     print(yangi)
# list = ["olma", "", "olma", "gilos", ""]
# takror(list)