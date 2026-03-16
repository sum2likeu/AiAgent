import os
import google.genai
from google.genai import types
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="reads files in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="reads the contents of a specific file",
            ),
        },
    required = ["file_path"]
    ),
    
)
def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if valid_target_dir == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(target_dir) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:    
        with open(target_dir, "r") as f:
            content = f.read(10000)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {10000} characters]'
            return content
    except Exception as e:
        return f"Error: {e}"