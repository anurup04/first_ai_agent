import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "gets content of file in a specified directory relative to the working directory, providing file content.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to access the  files from, relative to the working directory.",
                },
            },
            "required": ["file_path"],
        },
    },
}




def get_file_content(working_directory:str,file_path:str)->str:
    
    try:
        
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs,file_path))
        
        invalid_target_path = os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs

        if invalid_target_path :
            return f'Error: Cannot list "{target_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{target_path}"'
        
        with open(target_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if f.read(1):
                file_content_string += f'[...File "{target_path}" truncated at {MAX_CHARS} characters]'
       
        return file_content_string 

    except Exception as e:
        return f"Error: reading file: {e}"
    
    
