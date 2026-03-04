import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, directory)
        normed_path = os.path.normpath(joined_path)
        valid_target_dir = os.path.commonpath([absolute_path, normed_path]) == absolute_path
    except:
        return "Error: standard library calls with the given directories failed"
    #print(f"{working_directory} working")
    #print(f"{absolute_path} absolute")
    #print(f"{joined_path} joined")
    #print(f"{normed_path} normed")
    #print(directory)
    
    if valid_target_dir is False:
        print(f"Error: Cannot list {directory} as it is outside the permitted working directory")
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if os.path.isdir(joined_path) is False:
        print(f"Error: {directory} is not a directory")
        return f'Error: "{directory}" is not a directory'

    results=""
    for item in os.listdir(normed_path):
        try:
            file_size = str(os.path.getsize(normed_path + "/"+ item))
            is_dir = str(os.path.isdir(f"{normed_path}/{item}"))
            results = f"{results}\n- {item}: file_size={file_size}, is_dir={is_dir}"
        except:
            return "Error: standard library calls with the given directories failed"

    #print(results)
    return results

