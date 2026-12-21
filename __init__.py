# coding: utf-8
"""
Módulo Rocketbot para conectarse con groq AI usando su SDK oficial.

Para obtener el módulo/función que se está llamando:
    GetParams("module")

Para obtener variables desde Rocketbot:
    var = GetParams("nombre_variable")

Para modificar variables en Rocketbot:
    SetVar("nombre_variable", valor)

Para instalar el SDK:
    pip install groqai -t libs
"""

import os
import sys
from httpx import Timeout

base_path = tmp_global_obj["basepath"]  # type: ignore
cur_path = base_path + 'modules' + os.sep + \
    'GroqAI' + os.sep + 'scripts' + os.sep
libs_path = base_path + 'modules' + os.sep + 'GroqAI' + os.sep + 'libs' + os.sep
GetParams = GetParams  # type: ignore
SetVar = SetVar  # type: ignore
PrintException = PrintException  # type: ignore

if cur_path not in sys.path:
    sys.path.append(cur_path)

# Agregar la carpeta 'libs' al path si no está ya
if libs_path not in sys.path:
    sys.path.append(libs_path)

module = GetParams("module")

from audio_transcrib import process_file as process_audio  # type: ignore
from ocr_document import process_file as process_image  # type: ignore
from generate_text import generate_text  # type: ignore
from get_models import get_models  # type: ignore
from conect_groq import connect_to_groq  # type: ignore

DEFAULT_TIMEOUT = 60.0          # Grok default timeout.
DEFAULT_CONNECT_TIMEOUT = 5.0   # Grok default connection timeout

def to_seconds(timeout_value, default):
    timeout = default
    if timeout_value not in (None, ""):
        try:
            timeout = float(timeout_value)
        except ValueError:
            raise Exception("The timeout must be a number in seconds")
        if timeout <= 0:
            raise Exception("The Timeout must be greater than 0")

    return timeout

try:
    if module == "connect":
        api_key = GetParams("api_key")
        result_var = GetParams("result_var")
        connect_timeout = GetParams("connect_timeout") or ""
        read_timeout = GetParams("read_timeout") or ""
        timeout = Timeout(timeout= to_seconds(read_timeout, DEFAULT_TIMEOUT), connect= to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT))
        connect_to_groq(api_key, result_var, SetVar, PrintException, timeout=timeout)

    elif module == "get_models":
        result_var = GetParams("result_var")
        connect_timeout = GetParams("connect_timeout") or ""
        read_timeout = GetParams("read_timeout") or ""
        timeout = Timeout(timeout= to_seconds(read_timeout, DEFAULT_TIMEOUT), connect= to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT))
        get_models(result_var, SetVar, PrintException, timeout=timeout)

    elif module == "generate_text":
        prompt = GetParams("prompt")
        model = GetParams("model")
        result_var = GetParams("result_var")

        # Parámetros opcionales con valores por defecto
        # Ahora acepta valores entre 0 y 2
        temperature = GetParams("temperature")
        # Renombrado para coincidir con la API
        max_completion_tokens = GetParams("max_tokens")
        stop_sequence = GetParams("stop_sequence")

        connect_timeout = GetParams("connect_timeout") or ""
        read_timeout = GetParams("read_timeout") or ""
        timeout = Timeout(timeout= to_seconds(read_timeout, DEFAULT_TIMEOUT), connect= to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT))

        generate_text(
            prompt=prompt,
            model=model,
            result_var=result_var,
            temperature=temperature,
            # Pasamos el parámetro con el nombre antiguo por compatibilidad
            max_tokens=max_completion_tokens,
            stop_sequence=stop_sequence,
            SetVar=SetVar,
            PrintException=PrintException,
            timeout=timeout
        )

    elif module == "ocr_document":
        model = GetParams("model")
        file_path = GetParams("file_path")
        result_var = GetParams("result_var")
        message = GetParams("message")  # Nuevo parámetro opcional
        temperature = GetParams("temperature")  # Nuevo parámetro opcional

        # Procesar los parámetros opcionales
        if temperature:
            try:
                temperature = float(temperature)
            except ValueError:
                temperature = 0.7  # Valor por defecto si no es un número válido
        
        connect_timeout = GetParams("connect_timeout") or ""
        read_timeout = GetParams("read_timeout") or ""
        timeout = Timeout(timeout= to_seconds(read_timeout, DEFAULT_TIMEOUT), connect= to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT))

        process_image(
            model=model,
            file_path=file_path,
            result_var=result_var,
            message=message if message else "Por favor, describe lo que ves en esta imagen.",
            temperature=temperature if temperature is not None else 0.7,
            SetVar=SetVar,
            PrintException=PrintException,
            timeout=timeout
        )

    elif module == "audio_transcribe":
        model = GetParams("model")
        file_path = GetParams("file_path")
        result_var = GetParams("result_var")
        language = GetParams("language")  # Opcional
        prompt = GetParams("prompt")  # Opcional
        temperature = GetParams("temperature")  # Opcional

        # Procesar parámetros opcionales
        if temperature:
            try:
                temperature = float(temperature)
            except ValueError:
                temperature = 0  # Valor por defecto si no es un número válido
        
        connect_timeout = GetParams("connect_timeout") or ""
        read_timeout = GetParams("read_timeout") or ""
        timeout = Timeout(timeout= to_seconds(read_timeout, DEFAULT_TIMEOUT), connect= to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT))

        process_audio(
            model=model,
            file_path=file_path,
            result_var=result_var,
            language=language if language else None,
            prompt= None,
            temperature=temperature if temperature is not None else 0,
            timestamp_granularities=None,
            SetVar=SetVar,
            PrintException=PrintException,
            timeout=timeout
        )

    else:
        raise Exception(f"El módulo '{module}' no está implementado.")
except Exception as e:
    PrintException()
    raise e
