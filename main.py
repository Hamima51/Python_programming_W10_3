import sys
from A10_TLib import bubbleSort, displayValues, readValues


def main() -> None:
    print("Program starting.")
    if len(sys.argv) == 2:
        filename = sys.argv[1]
        print(f"The filename '{filename}' was passed via CLI.")
    else:
        filename = input("Insert filename: ")

    values = readValues(filename)
    displayValues(filename, values, "Raw")

    asc_values = values.copy()
    bubbleSort(asc_values, True)
    displayValues(filename, asc_values, "Ascending")

    desc_values = values.copy()
    bubbleSort(desc_values, False)
    displayValues(filename, desc_values, "Descending")


if __name__ == "__main__":
    main()
