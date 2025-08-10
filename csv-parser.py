import io
import sys
import csv

def change_entry(csv_file, r, c, newvalue):

    # save new data copy to memory
    data = [] 
    csv_reader = csv.reader(csv_file)
    for row in csv_reader:
       data.append(row)
    
    # modify cell

    # write to output file
    



def print_entry(csv_file, row_number, column_name):
    csv_dict_reader = csv.DictReader(csv_file)
    for _ in range(row_number):
        next(csv_dict_reader)
    print(next(csv_dict_reader)[column_name])
    csv_file.seek(0)


def print_row(csv_file, row_number):
    lines = csv_file.readlines()
    # reader only returns a string, not a dict.
    print(lines[row_number])
    csv_file.seek(0)


def csv_summary(csv_file):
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
    csv_file.seek(0)


def main():
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        print("please enter filepath to csv as an argument")

    # open file stream, get summary, print a row, and close the file stream
    f = open(filepath, mode='r+', encoding='utf-8', newline='')
    csv_summary(f)
    print_row(f, 30)
    print_entry(f, 30, 'Geographic Area Name (NAME)')
    f.close()


if __name__ == "__main__":
    main()
