import random
def get_ticket_numbers (min_num, max_num, quantity):
    try:
        a = int(min_num)
        b = int(max_num)
        c = int(quantity)
    except ValueError, TypeError:
        print ("некорректные параметры(введён текст вместо целых чисел)")
        return

    if min_num==int(min_num) and max_num==int(max_num) and quantity==int(quantity):
        print("супер")
        if max_num>1000 or min_num<1 or (max_num-min_num)<(quantity)-1 or max_num<=min_num:
            print("некорректные параметры(ошибка диапазанов)")
    else:
        print("некорректые параметры(указаны нецелые цисла)")
        return
    spisok_lotereyi=range(min_num, max_num+1)
    print(spisok_lotereyi)
    vyigrish_vash = random.sample(spisok_lotereyi, quantity)
    vygrish_chisla_podryad = sorted(vyigrish_vash)
    return vygrish_chisla_podryad


print (f"выигрышные числа:    {get_ticket_numbers(1, 1000, 6 )}")