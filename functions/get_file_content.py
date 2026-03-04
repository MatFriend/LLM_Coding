from config import MAX_CHARS
import os
from google import genai
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="""Lists the content of a specified file. If the content is longer than 10 000 Chars,
    the function will add text to the end of the content stating that the file was truncated.
    The file is in a specified directory relative to the working directory""",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the file the content will be read from, relative to the working directory",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, file_path)
        normed_path = os.path.normpath(joined_path)
        valid_target_dir = os.path.commonpath([absolute_path, normed_path]) == absolute_path
    except:
        return "Error: standard library calls with the given directories failed"
    #print(f"{working_directory} working")
    #print(f"{absolute_path} absolute")
    #print(f"{joined_path} joined")
    #print(f"{normed_path} normed")
    #print(working_directory)
    #print(file_path)

    if valid_target_dir is False:
        print(f"Error: Cannot list {file_path} as it is outside the permitted working directory")
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    

    try:
        if os.path.isfile(normed_path) is False:
            print(f'Error: File not found or is not a regular file: "{file_path}"')
            return f'Error: File not found or is not a regular file: "{file_path}"'
    except:
        print("Error: file path is not valid") 
        return "Error: file path is not valid"

    try:
        with open(normed_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if f.read(1):
                print(f'[...File "{file_path}" truncated at {MAX_CHARS} characters]')
                #print(str(len(file_content_string)))
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            print(str(len(file_content_string)))
            print(file_content_string)
            return file_content_string

    except:
        print("file object calls ")
        return "Error: file object calls did not work"
