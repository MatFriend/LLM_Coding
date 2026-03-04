import os
import subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="""
    Will run a specified python file relative to the working directory.
    Takes arguments that can be will be passed to the python file.
    Can only run files ending in ".py". This function will return a string that contains
    stdout and stderr output.
    """,
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of file that will be run, should end in .py"
            ),
            "args": types.Schema( 
                type=types.Type.ARRAY,
                description="A list of arguments to be passed to the python file",
                items = types.Schema(
                        type=types.Type.STRING,
                        description="a single argmunent to be passed to the python file",
                ),
            ),

        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_path = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute_path, file_path)
        normed_path = os.path.normpath(joined_path)
        valid_target_dir = os.path.commonpath([absolute_path, normed_path]) == absolute_path
    except:
        return "Error: os calls for file path and working directory did not work"
 
    if valid_target_dir is False:
        print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if os.path.isfile(normed_path) is False:
        print(f'Error: "{file_path}" does not exist or is not a regular file')
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if file_path[len(file_path)-3:]  != ".py":
        print(f'Error: "{file_path}" is not a Python file')
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", normed_path]
    if args != None:
        command.extend(args)

    file_content_string=""
    #try:
        #with open(normed_path, "r") as f:
            #file_content_string = f.read(MAX_CHARS)

            #if f.read(1):
                #print(f'[...File "{file_path}" truncated at {MAX_CHARS} characters]')
                #print(str(len(file_content_string)))
                #file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            #print(str(len(file_content_string)))
            #print(file_content_string)
    #except:
        #print("file object calls ")
        #return "Error: file object calls did not work"
    try:
        result = subprocess.run(command, stdin=open(normed_path, "r"), capture_output=True, text=True, timeout=30)
    except:
        print(f"Error: 1 execution Python file: {file_path}")
        return f"Error: execution Python file: {file_path}"


    try:
        return_code = result.returncode
        if return_code != 0:
            return_string = return_string + f"Process exited with code {return_code}"
    except:
        print(f"Error: 2 execution Python file: {file_path}")
        return f"Error: execution Python file: {file_path}"
    return_stdout = result.stdout
    return_stderr = result.stderr

    return_string = ""
    #try:
    if return_stdout and return_stderr == None:
        return_string = return_string + "No output produced"
    else:
        return_string = return_string + f"STDOUT: {return_stdout}STDERR: {return_stderr}"
    #except:
        #print(f"Error: 3 execution Python file: {file_path}")
        #return f"Error: execution Python file: {file_path}"
    #print(normed_path)
    print(return_string)
    return return_string

