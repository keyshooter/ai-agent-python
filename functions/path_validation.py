import os


# Checks that the target path and the working path are co-related
# Any sort of exception is must be catch by the caller function
# Returns if the path is valid and the file path 
def path_validation(working_directory: str, file_path: str) -> tuple[bool, str]:

    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

    return os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs, target_file
