print(7+5)
"""
funksiyalar parametrine gore: parametrli ve parametrsiz
qiymet qaytarmagina gore : qiymet qaytaran ve qiymet qaytarmayan olur
"""
# 1. bu funksiya qiymet qaytarmayan parametrli funksiyadir
def cemleme (a, b): # bu funksiyanin yaradilmasidir
# def cemleme (a = 1,b = 1) bele yazaraq cemleme (10) bu kodu erorsuz islede biliriy
    print(a+b)
# funksiya cagirmanin limiti yoxdu br defe madel yazaririq onu isdediyimiz qeder cagiririq
cemleme(6,9) # bu fuunksiyanin cagirilmasidir
cemleme(-78,25)
#cemleme(10 , 6, 25) bu bele yazsan eror verecek amma hellidi var


def cemleme2(g):
    cem = 0
    for i in g:
        cem +=i
    print(cem)

lst1=[5, 7, 6, -4, 10]

cemleme2(lst1)


# 2. qiymet qaytarmayan parametrsiz funksiya cox istifade olmuyan
def salamlama():
    print("salam")

salamlama()

# 3. parametrsi qiymet qaytaran  funksiya
def reqem_oturen():
    return 5

# returnden sonra nese yzmaq olmaz
a=7 * reqem_oturen()
print(a)


def araliq_cemi():
    cem = 0
    for i in range(11):
        cem += i
    return cem
print (araliq_cemi())

# 4.parametrli qiymet qaytaran funksiya
def ededin_kvadrati(eded):
    c=eded ** 2
    return c
number = int (input("bir eded daxil edin: "))
a = ededin_kvadrati(number)
print(a)
