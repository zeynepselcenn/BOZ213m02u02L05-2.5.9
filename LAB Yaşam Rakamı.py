date = input("Doğum tarihinizi girin (8 basamaklı): ")

if len(date) == 8 and date.isdigit():

    while len(date) > 1:
        total = 0

        for number in date:
            total += int(number)

        date = str(total)

    print("Yaşam Rakamınız: " + date)

else:
    print("Hatalı tarih girdiniz!")
