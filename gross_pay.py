# Calculate gross pay from hours worked and the hourly rate.

def main():
    hours = float(input('Enter the hours worked this week: '))
    pay_rate = float(input('Enter the hourly pay rate: '))
    gross_pay = hours * pay_rate
    print(f'Gross pay: ${gross_pay:,.2f}')


if __name__ == '__main__':
    main()
