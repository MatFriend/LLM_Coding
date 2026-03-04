import os
from google import genai
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="""Writes content from the user to a specified file relative to the working directory.
    The function will overwrite all previous content with the enw content""",
    #description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of file that will be written to, relative to working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that will be written to the file",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, file_path)
        normed_path = os.path.normpath(joined_path)
        valid_target_dir = os.path.commonpath([absolute_path, normed_path]) == absolute_path
    except:
        return "Error: os calls for file path and working directory did not work"
 
    if valid_target_dir is False:
        print(f"Error: Cannot list {file_path} as it is outside the permitted working directory")
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
                                     
    if os.path.isdir(file_path):
        print(str(os.path.isdir(file_path)))
        print(f'Error: Cannot write to "{file_path}" as it is a directory')
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(os.path.dirname(normed_path), exist_ok=True)
    except:
        print("Error: makedirs function did not work")
        return "Error: makedirs function did not work"

    try:
        with open(normed_path, "w") as f:
            f.write(content) 
    except:
        print("write did not work")
        return "Error: write did not work"

    print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

        

        
