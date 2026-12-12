import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the .py file in a specified directory relative to the working directory, providing the results of .py file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to a .py file from, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        },
                    "description": "optional arguments for runiing .py file",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs,file_path))
    
        if os.path.commonpath([working_dir_abs,target_path]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]

        if args:
            command.extend(args)
        
        result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        
        output_str = ""

        if result.returncode != 0:
            output_str  += f"Process exited with code {result.returncode} \n"

        if (not result.stdout) and (not result.stderr) :
            output_str += "No output produced \n"
        else: 
            if result.stdout:
                output_str += f"STDOUT: {result.stdout} \n"
            if result.stderr:
                output_str += f"STDERR: {result.stderr} \n"
        
        return output_str

    except Exception as e:

        return f"Error: executing Python file: {e}"
        
        
    
