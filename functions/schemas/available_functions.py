from google.genai import types

from functions.schemas.get_files_info_schema import get_files_info_schema
from functions.schemas.get_file_content_schema import get_file_content_schema
from functions.schemas.run_python_file_schema import run_python_file_schema
from functions.schemas.write_file_content_schema import write_file_content_schema

available_functions = types.Tool(
    function_declarations=[
        get_files_info_schema,
        get_file_content_schema,
        run_python_file_schema,
        write_file_content_schema,
    ],
)
