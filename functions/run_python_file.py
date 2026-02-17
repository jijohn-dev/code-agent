import os
import subprocess as sp

def run_python_file(working_directory, file_path, args=None):
	try:
		abs_path = os.path.abspath(working_directory)
		target_file = os.path.normpath(os.path.join(abs_path, file_path))

		valid_target_file = os.path.commonpath([abs_path, target_file]) == abs_path

		if not valid_target_file:
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

		if not os.path.isfile(target_file):
			return f'Error: "{file_path}" does not exist or is not a regular file'

		if target_file[-3:] != ".py":
			return f'Error: "{file_path}" is not a Python file'

		command = ["python", target_file]

		if args is not None:
			command.extend(args)

		status = sp.run(command, cwd=abs_path, capture_output=True, text=True, timeout=30)

		res = ""

		if status.returncode != 0:
			res += f"Process exited with code {status.returncode}\n"
		
		if len(status.stdout) > 0:
			res += f"STDOUT: {status.stdout}"
		if len(status.stderr) > 0:
			res += f"STDERR: {status.stderr}"
		if len(status.stdout) == 0 and len(status.stderr) == 0:
			res += "No output produced"
		
	except Exception as e:
		return f"Error: executing Python file: {e}"

	return res