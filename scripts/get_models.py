from groq_client import get_client, TIMEOUT  # Import function to get client and default timeout
import traceback  # For capturing error traces


def get_models(result_var, SetVar, PrintException, timeout=TIMEOUT):
    """
    Obtiene la lista de modelos disponibles usando el cliente global de Groq.

    :param result_var: Nombre de la variable para almacenar la lista de modelos.
    :param SetVar: Función para establecer variables en Rocketbot.
    :param PrintException: Función para imprimir excepciones en Rocketbot.
    :param timeout: Tiempo de timeout para los request hacia Grok.
    """
    try:
        print("\n=== Getting list of Groq AI models ===")
        
        # Establecer resultado por defecto
        SetVar(result_var, [])
        
        # Obtener el cliente
        client = get_client()
        if not client:
            error_msg = "ERROR: You must connect to Groq AI before using this command. Please run the connection module first."
            print(error_msg)
            raise Exception(error_msg)

        print("Getting available models...")
        # Obtener la lista de modelos
        response = client.models.list(timeout=timeout)

        # Extraer los IDs de los modelos
        model_ids = [model.id for model in response.data]
        
        if not model_ids:
            print("Warning! No available models found.")
        else:
            print("\nAvailable models:")
            for model_id in model_ids:
                print(f"- {model_id}")

        # Guardar la lista en la variable de resultado
        SetVar(result_var, model_ids)
        print("\n✓ Model list retrieved successfully!")

    except Exception as e:
        error_msg = f"Error getting model list: {str(e)}"
        print(error_msg)
        print("\nError details:")
        print(traceback.format_exc())
        if PrintException:
            PrintException()
        raise Exception(error_msg)