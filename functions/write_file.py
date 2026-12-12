import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "write conten on files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to write content in that file from, relative to the working directory (default is the working directory itself                                         )",    
                },
                "content":{
                    "type":"string",
                    "description":"content to write in the given file.",        
                },
            },
             "required": ["file_path","content"],
        },
    },
}


def write_file(working_directory:str,file_path:str,content:str)->str:
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        
        target_path = os.path.normpath(os.path.join(working_dir_abs,file_path))
        
        invalid_target_path = os.path.commonpath([working_dir_abs,target_path]) != working_dir_abs
        
        if invalid_target_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory' 
       
        if  os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(target_path)     
        os.makedirs(parent_dir,exist_ok=True)

        with open(target_path,"w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: write_file: {e}"

    
