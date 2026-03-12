# tools.py — Herramientas built-in de strands-agents-tools listas para usar.
#
# Algunas herramientas del paquete (file_read, file_write, http_request,
# python_repl) son funciones crudas con TOOL_SPEC propio y requieren
# envoltura explícita. Este módulo las exporta ya envueltas.
# current_time, calculator y think ya son DecoratedFunctionTool y se
# re-exportan directamente.

from strands.tools.tools import PythonAgentTool

from strands_tools.current_time import current_time          # ya decorada
from strands_tools.calculator   import calculator            # ya decorada
from strands_tools.think        import think                 # ya decorada

from strands_tools.file_read    import file_read    as _file_read,    TOOL_SPEC as _FR
from strands_tools.file_write   import file_write   as _file_write,   TOOL_SPEC as _FW
from strands_tools.http_request import http_request as _http_request, TOOL_SPEC as _HR
from strands_tools.python_repl  import python_repl  as _python_repl,  TOOL_SPEC as _PR

file_read    = PythonAgentTool("file_read",    _FR, _file_read)
file_write   = PythonAgentTool("file_write",   _FW, _file_write)
http_request = PythonAgentTool("http_request", _HR, _http_request)
python_repl  = PythonAgentTool("python_repl",  _PR, _python_repl)

__all__ = [
    "current_time", "calculator", "think",
    "file_read", "file_write", "http_request", "python_repl",
]
