import os

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
        
        abs_working_dir = os.path.abspath(working_directory)
        abs_target_dir = os.path.abspath(full_path)
        if not abs_target_dir.startswith(abs_working_dir):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.exists(abs_target_dir):
            return f'Error: "{directory}" does not exist'
        
        if not os.path.isdir(abs_target_dir):
            return f'Error: "{directory}" is not a directory'
        result = []
        for item in os.listdir(abs_target_dir):
            item_path = os.path.join(abs_target_dir, item)
            try:
                file_size = os.path.getsize(item_path)
                is_dir = os.path.isdir(item_path)
                result.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
            except Exception as e:
                result.append(f"- {item}: file_size=unknown, is_dir={os.path.isdir(item_path)}")
        return "\n".join(result)
    except Exception as e:
        return f"Error: {str(e)}"