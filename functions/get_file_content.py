import os

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.join(working_directory, file_path)
        
        abs_working_dir = os.path.abspath(working_directory)
        abs_target_file = os.path.abspath(full_path)
        
        if not abs_target_file.startswith(abs_working_dir):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_target_file, "r") as f:
            content = f.read(MAX_CHARS)
            if len(content) >= MAX_CHARS:
                content += f'[...File "{file_path}" truncated at 10000 characters]'
            return content
            
    except Exception as e:
        return f"Error: {str(e)}"
        