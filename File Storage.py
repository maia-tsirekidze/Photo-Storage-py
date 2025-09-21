import math
def number_of_files(file_size, file_unit, drive_size_gb):
    b = file_size  
    kb = file_size * 1000
    mb = file_size * 1000 *1000
    gb = 1000 * 1000 * 1000
    if file_unit == "B":
        return math.floor(drive_size_gb*gb/b)
    elif file_unit == "KB":
        return math.floor(drive_size_gb*gb/kb)
    elif file_unit == "MB":
        return math.floor(drive_size_gb*gb/mb)


print (number_of_files(500, "KB", 1))