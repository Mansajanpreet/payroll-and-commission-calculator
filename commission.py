# Calculate sales commissions for one or more salespeople.

def main():
    keep_going = 'y'
    while keep_going.lower() == 'y':
        sales = float(input('Enter the amount of sales: '))
        comm_rate = float(input('Enter the commission rate (%): '))
        commission = sales * (comm_rate / 100)
        print(f'The commission is ${commission:,.2f}')
        keep_going = input('Calculate another commission? (y for yes): ')


if __name__ == '__main__':
    main()
