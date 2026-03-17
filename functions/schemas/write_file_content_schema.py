from google.genai import types

write_file_content_schema = types.FunctionDeclaration(
    name="write_file_content",
    description="Write a given content on a specific file relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content to be written in the specified file_path",
            ),
        },
        required=["file_path", "content"],
    ),
)
