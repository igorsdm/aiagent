import os


def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs_path = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_dir_abs_path, directory))

        valid_target_dir = (
            os.path.commonpath([working_dir_abs_path, target_dir])
            == working_dir_abs_path
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        dir_content = os.listdir(target_dir)

        results = list()

        for content in dir_content:
            content_path = os.path.join(target_dir, content)

            results.append(
                f"- {content}: file_size={os.path.getsize(content_path)} bytes, is_dir={os.path.isdir(content_path)}"
            )

        return "\n".join(results)

    except Exception as e:
        return f"Error: {e}"
