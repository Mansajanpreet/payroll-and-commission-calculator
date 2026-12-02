import commission
import count_commission
import gross_pay


def main():
    while True:
        print('\nPAYROLL AND COMMISSION CALCULATOR')
        print('1. Calculate gross pay')
        print('2. Calculate sales commission')
        print('3. Calculate commission for multiple salespeople')
        print('4. Exit')
        choice = input('Choose an option (1-4): ')

        try:
            if choice == '1':
                gross_pay.main()
            elif choice == '2':
                commission.main()
            elif choice == '3':
                count_commission.main()
            elif choice == '4':
                print('Goodbye!')
                break
            else:
                print('Please choose a number from 1 to 4.')
        except ValueError:
            print('Please enter valid numbers.')


if __name__ == '__main__':
    main()
