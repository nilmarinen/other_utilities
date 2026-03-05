def remove_empty_lines(input_file, output_file):
    """
    Removes all empty lines from a text file and creates a new file.
    The first line of the output file contains the count of non-empty lines.
    
    Args:
        input_file (str): Path to the input .txt file
        output_file (str): Path to the output .txt file
        
    Returns:
        int: Number of non-empty lines in the output file
    """
    try:
        # Read the input file and filter out empty lines
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Remove empty lines (lines with only whitespace are also considered empty)
        non_empty_lines = [line for line in lines if line.strip()]
        
        # Count the lines
        line_count = len(non_empty_lines)
        
        # Write line count as first line, then all non-empty lines to the output file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"{line_count}\n")
            f.writelines(non_empty_lines)
        
        return line_count
    
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        return -1
    except Exception as e:
        print(f"Error: {e}")
        return -1


if __name__ == "__main__":
    # Get input filename from user
    input_filename = input("Enter the name of the .txt file to process: ").strip()
    output_filename = "output_" + input_filename
    
    print(f"Processing file: {input_filename}")
    line_count = remove_empty_lines(input_filename, output_filename)
    
    if line_count >= 0:
        print(f"Successfully created: {output_filename}")
        print(f"Total number of non-empty lines: {line_count}")
    else:
        print("Failed to process the file.")
