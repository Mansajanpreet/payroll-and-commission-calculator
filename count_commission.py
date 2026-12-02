# Calculate commission for a specified number of salespeople.

def main():
    count = 1
    salespeople = int(input('Enter the number of salespeople: '))
    while count <= salespeople:
        sales = float(input(f'Enter sales for salesperson {count}: '))
        comm_rate = float(input('Enter the commission rate (%): '))
        commission = sales * (comm_rate / 100)
        print(f'The commission is ${commission:,.2f}')
        count += 1


if __name__ == '__main__':
    main()
