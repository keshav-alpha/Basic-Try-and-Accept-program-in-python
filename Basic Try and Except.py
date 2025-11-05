#Basic Try and Except
#Program 1
try:
    a= int(input("Enter first number: "))
    b= int(input("Enter another number: "))
    divide = a/b
    print("Result:",divide)
except ZeroDivisionError:
        print("you cannot divide by zero")


#Program 2
try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)
except ValueError:
    print("Invalid input! Please enter a valid age.")   

#Program 3
try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)
    file.close()    
except FileNotFoundError:
    print("File not found. Please check the file path.")


#Program 4
try:
    my_list = [1, 2, 3]
    print(my_list[4])
except IndexError:
    print("Index out of range. The list has fewer than 5 elements.")


#Program 5
try:
    num = int("abc")
    print("Converted number:", num)
except ValueError:
    print("Conversion error. Please provide a valid integer string.")  


#Program 6 
try:
    a= int(input("Enter first number: "))
    b= int(input("Enter another number: "))
    divide = a/b  
    print("Result:",divide)
except (ZeroDivisionError, ValueError) as e:
        print("An error occurred:", e)   


#Program 7  
try:
    file_name = input("Enter the file name: ")
    file = open(file_name, "r")
    content = file.read()   
    print(content)
except FileNotFoundError:
    print("File not found. Please check the file path.")
finally:   
     print("Execution completed.")

#Program 8
#write a program to open a file and read data. Ensure the file is always closed using finally
try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found. Please check the file path.")
finally:
    file.close()


#program 9
try:
    a= int(input("Enter first number: "))
    b= int(input("Enter another number: "))
    divide = a/b  
    print("Result:",divide)
except ZeroDivisionError:
        print("you cannot divide by zero")
finally:
    print("Program Finished.")     


#Program 10
try:
    my_list = [1, 2, 3,4,5,6]
    print(my_list[5])
except IndexError:
    print("Index out of range. The list has fewer than 6 elements.")
finally:
    print("Execution completed.")

#program 11
try:
    a= int(input("Enter first number: "))
    b= int(input("Enter another number: "))
    divide = a/b  
    print("Result:",divide)
except (ZeroDivisionError, ValueError) as e:
        print("An error occurred:", e)
finally:
    print("Done.") 

#program 12
try:
    file = open("data.txt", "x")  # 'x' mode creates a new file
    print("File created successfully.")
except FileExistsError:
    print("File already exists.")
finally:
    try:
        file.close()
    except NameError:
        pass 