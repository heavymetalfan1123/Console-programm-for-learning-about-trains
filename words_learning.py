import csv 
import random
#
# критирерий - тип инженерии к которому относиться понятие
# civil,mechanical,electrical,computer
#
#
def open_file(filename):
    with open(f'{filename}.csv', newline='') as csvfile:
        spam_arr = []
        spamreader = csv.reader(csvfile)
        for row in spamreader:
            spam_arr.append(row)
    return spam_arr
             

def write_file(filename,*args):
    with open(f"{filename}.csv","a+", newline="") as newfile:
            writ = csv.writer(newfile)
            writ.writerow([*args])
def check_memory(filename,errors, met,cont ):
    errs = 0
    words_arr = open_file(filename)
    if   cont: 
        mw_words_arr = []
        for e in words_arr:
            if e[2] == cont:
                mw_words_arr.append(e)
        words_arr = mw_words_arr
    print("Учитывайте что после 3 ошибок меняется слово, ошибки были высчитаны автором!\nтакже напишите DONNOW если не знаете")
    #print(words_arr)
    if met.lower() =="о-т":
        for i in range(len(words_arr)):
            random_el = words_arr.pop(random.randint(0,len(words_arr)-1))
            print(f"{random_el[0]} выведите определение данного слова на английском")
            
            for j in range(errors):
                user_answer = input()
                if user_answer.lower() == random_el[1].lower():
                    break
                elif user_answer.lower() =="donnow" :
                    errs +=1
                    break
                else:
                    errs +=1
                    print("Ошибка")
    if met.lower() =="т-о":
        for i in range(len(words_arr)):
            random_el = words_arr.pop(random.randint(0,len(words_arr)-1))
            print(f"{random_el[1]} выведите слово на английском")
            
            for j in range(errors):
                user_answer = input()
                if user_answer.lower() == random_el[0].lower():
                    break 
                elif user_answer.lower() =="donnow" :
                    errs +=1
                    break
                else:
                    errs +=1
                    print("Ошибка")
    print(f"вы совершили {errs} ошибок")

            


    #for i in open_file(filename):
    #print(words_arr)
print("|ДОБРО ПОЖАЛОВАТЬ В АНКИ ДЛЯ БЕДНЫХ|\n|КРАТКАЯ НАВИГАЦИЯ ПО КОМАНДАМ|\n|запись - запись значений  (1)  |\n|запоминание - режим запоминания(2)|\n|вывод - вывод словаря в формате Слово-значение-контекст(3)  |\n|выход - выход из програмы     |")
continuing = True
while continuing:
    user_input = input("Ведите режим: ")
    if user_input =="1":
        n = input("Введите количество слов которе вы введете: ")
        try:
            n = int(n)
            for _ in range(n):
                word = input("Слово:")
                meaning = input("Значение:")
                category = input("category:")
                write_file("RailTerminology",word,meaning,category)
        except:
            print("Неправильный ввод начинайте по новой")
    elif user_input =="2":    
        var = input("Выберите режим запоминания:\n о-т - пишете определение\n т-о пишете слово \n")
        kon = input("напишите контекст\n")
        check_memory("RailTerminology",3,var,kon)
    elif user_input =="3":
        for el in open_file("RailTerminology"):
            print(" - ".join(el))
    elif user_input =="выход":
        continuing = False 
    elif user_input == "help":
        print("|ДОБРО ПОЖАЛОВАТЬ В АНКИ ДЛЯ БЕДНЫХ|\n|КРАТКАЯ НАВИГАЦИЯ ПО КОМАНДАМ|\n|запись - запись значений  (1)  |\n|запоминание - режим запоминания(2)|\n|вывод - вывод словаря       (3)  |\n|выход - выход из програмы     |\n| help - помощ     |")

    else:
        print("Пересмотрите свои отношения к вводу комманд")

    

