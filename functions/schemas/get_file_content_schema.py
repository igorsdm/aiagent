from google.genai import types

get_file_content_schema = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a specific file relative to the working directory. The file content is truncated if it's content is bigger then 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"],
    ),
)
