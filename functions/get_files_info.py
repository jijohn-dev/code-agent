import os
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
    )
)

schema_get_file_content = types.FunctionDeclaration(
	name="get_file_content",
    description="Read the contents of the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read from, realative to the working directory",
            ),
        },
    )
)

schema_run_python_file = types.FunctionDeclaration(
	name="run_python_file",
    description="Runs the specified Python file in a subprocess and prints and output that is produced",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run",
            ),
			"args": types.Schema(
                type=types.Type.ARRAY,
				items=types.Schema(
					type=types.Type.STRING
				),
                description="List of arguments to pass to function call",
            )
        },
    )
)

schema_write_file = types.FunctionDeclaration(
	name="write_file",
    description="Write the specified content to specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to",
            ),
			"content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to file",
            )
        },
    )
)

def get_files_info(working_directory, directory="."):
	abs_path = os.path.abspath(working_directory)
	target_dir = os.path.normpath(os.path.join(abs_path, directory))

	# Will be True or False
	valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path

	if not valid_target_dir:
		return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

	if not os.path.isdir(target_dir):
		return f'Error: "{directory}" is not a directory'

	res = ""
	for item in os.listdir(target_dir):
		filesize = os.path.getsize(os.path.join(target_dir, item))
		is_dir = os.path.isdir(os.path.join(target_dir, item))
		res += f" - {item}: filesize={filesize} bytes, is_dir={is_dir}\n"

	return res