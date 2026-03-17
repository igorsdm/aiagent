from google.genai import types

run_python_file_schema = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a specific python file with optional arguments relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional args to be passed to the python file when running it",
            ),
        },
        required=["file_path"],
    ),
)
