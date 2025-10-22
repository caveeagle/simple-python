
filename_readable = './test.txt'

filename_writable = './test_write.txt'

##############################################


# Read and get an array of strings:

try:

    with open(filename_readable, 'r') as my_file:
    
        lines = [line.strip() for line in my_file if line.strip()]  # Exclude empty strings
        
    # print(lines)    

except FileNotFoundError:
    print("File not found:", DATA_DIR + filename)
except PermissionError:
    print("Permission error:", DATA_DIR + filename)
except OSError as e:
    print("General OS file error:", e)


##############################################

# read and write into other file:

with open(filename_readable, 'r') as my_file:

    with open(filename_writable, 'w') as output_file:

        for line in my_file:
            
            output_file.write(line.upper())
       
print('Process completed')    
    
##############################################
