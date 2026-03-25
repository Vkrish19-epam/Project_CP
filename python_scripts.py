print ("Hello")
# write a python code to read the csv files and 

import csv
import pandas as pd

# Method 1: Using csv module
def read_csv_with_csv_module(filename):
    """Read CSV file using built-in csv module"""
    data = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            headers = next(csv_reader)  # Read headers
            for row in csv_reader:
                data.append(row)
        print(f"Successfully read {filename}")
        print(f"Headers: {headers}")
        print(f"Number of rows: {len(data)}")
        return data
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
    except Exception as e:
        print(f"Error reading file: {e}")

# Method 2: Using pandas (more convenient for data analysis)
def read_csv_with_pandas(filename):
    """Read CSV file using pandas"""
    try:
        df = pd.read_csv(filename)
        print(f"Successfully read {filename} with pandas")
        print(f"Shape: {df.shape}")  # Number of rows and columns
        print(f"\nFirst few rows:\n{df.head()}")
        return df
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
    except Exception as e:
        print(f"Error reading file: {e}")

# Example usage
if __name__ == "__main__":
    # Replace 'your_file.csv' with your actual CSV file path
    csv_filename = "your_file.csv"
    
    # Uncomment the method you want to use:
    # data = read_csv_with_csv_module(csv_filename)
    # df = read_csv_with_pandas(csv_filename)