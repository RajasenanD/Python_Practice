#leap year
while True:
    n = int(input('Enter a year: '))
    if n % 4 == 0 :
        print('Its a leap year')

    elif n % 100 == 0:
         print('Its not a leap year')
    elif n % 100 == 0 and n % 400 == 0:
        print('Its a leap year')
    else:
        print('Its not a leap year')    
    print('Do you want to continue?')
    answer = input('Enter yes or no: ')
    if answer == 'no':
        break
    else:
        continue