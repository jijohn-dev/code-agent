import os

def write_file(working_directory, file_path, content):
	try:
		abs_path = os.path.abspath(working_directory)
		target_file = os.path.normpath(os.path.join(abs_path, file_path))

		valid_target_file = os.path.commonpath([abs_path, target_file]) == abs_path

		if not valid_target_file:
			return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'

		if os.path.isdir(target_file):
			return f'Error: Cannot write to "{file_path}" as it is a directory'

		parent_dir = os.path.abspath(os.path.join(target_file, os.path.pardir))

		os.makedirs(parent_dir, exist_ok=True)

		with open(target_file, 'w') as f:
			f.write(content)

	except Exception as e:
		return f"Error: {e}"

	return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'