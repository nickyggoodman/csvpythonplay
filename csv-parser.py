import io
import sys
import csv

def change_entry(filepath, r, c, newvalue):
    # save new data copy to memory
    data = [] 
    with open(filepath, mode='r', encoding='utf-8', newline='') as csv_file:
        csv_reader = csv.reader(csv_file)
        for row in csv_reader:
           data.append(row)
    
    # modify cell, row major
    if 0 <= r < len(data) and 0 <= c < len(data[r]):
        data[r][c] = newvalue
    else:
        print("row and/or column out of bounds")

    # write to output file
    with open(filepath, mode='w', encoding='utf-8', newline='') as csv_file:
        csv_writer = csv.writer(csv_file)
        csv_writer.writerows(data)


def print_entry(filepath, row_number, column_name):
    with open(filepath, mode='r', encoding='utf-8', newline='') as csv_file: 
        csv_dict_reader = csv.DictReader(csv_file)
        for _ in range(row_number):
            next(csv_dict_reader)
        print(next(csv_dict_reader)[column_name])
        csv_file.seek(0)


def print_row(filepath, row_number):
    with open(filepath, mode='r', encoding='utf-8', newline='') as csv_file: 
        lines = csv_file.readlines()
        # reader only returns a string, not a dict.
        print(lines[row_number])


def csv_summary(filepath):
    with open(filepath, mode='r', encoding='utf-8', newline='') as csv_file: 
        # print columns
        csv_reader = csv.reader(csv_file, delimiter=',')
        print("Columns:")
        for column in next(csv_reader):
            print(column)
        # print number of rows
        length = 0
        for row in csv_reader:
            length +=1
        print("Number of columns = ", length)


def main():
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        print("please enter filepath to csv as an argument")

    csv_summary(filepath)
    print_row(filepath, 30)
    print_entry(filepath, 30, 'Geographic Area Name (NAME)')
    change_entry(filepath, 3, 3, 'TESTTESTTEST')


if __name__ == "__main__":
    main()
