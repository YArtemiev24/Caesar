def encrypt(text, shift):
    alfavit = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
    result = ''
    
    for i in text:
        word = alfavit.find(i)
        if i in alfavit:
            new_word = word + shift
            result += alfavit[new_word]
        else:
            result += i
    
    print(result)

def decrypt(text):
    alfavit = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'

    for shift in range(len(alfavit)):
        result = ''
        for char in text:
            if char in alfavit:
                position = alfavit.find(char)
                new_position = (position - shift) % len(alfavit)
                result += alfavit[new_position]
            else:
                result += char
        print(result)

encrypt(input("Сообщение для шифровки: ").upper(), int(input('Шаг шифровки: ')))
decrypt(input("Введите зашифрованное сообщение: ").upper())