import database

def realizar_busqueda_producto(termino_busqueda, es_vulnerable):
    """
    Lógica de negocio: Ejecuta la búsqueda en la base de datos.
    ESTA VERSIÓN ES INTENCIONALMENTE VULNERABLE A SQL INJECTION.
    """
    # 1. Conectar
    conn, error = database.get_db_connection()
    if not conn:
        return None, "", f"Error de conexión: {error}"

    query_text = ""

    try:
        cursor = conn.cursor()
        
        # ---------------------------------------------------------
        # 🔴 ZONA DE PELIGRO: CONSTRUCCIÓN DE QUERY VULNERABLE
        # ---------------------------------------------------------
        # Al usar f-string (f"..."), el texto del usuario se pega
        # directamente en el comando, permitiendo inyecciones como:
        # ' OR '1'='1
        # ---------------------------------------------------------
        #query = f"SELECT * FROM productos WHERE nombre = '{termino_busqueda}'"
        #query_text = query # Guardamos el texto para mostrarlo en la pantalla
        #cursor.execute(query) # Ejecutamos la consulta "sucia"
        #PARAMETRIZADO- 
        query = "SELECT * FROM productos WHERE nombre = %s"
        #PARAMETRIZADO- 
        query_text = f"SELECT * FROM productos WHERE nombre = '{termino_busqueda}'"      
        # PARAMETRIZADA- 
        cursor.execute(query, (termino_busqueda,))
        
        # Obtenemos resultados
        resultados = cursor.fetchall()
        return resultados, query_text, None

    except Exception as e:
        # Capturamos errores de SQL (útil para ver si la sintaxis se rompió)
        return None, query_text, str(e)
        
    finally:
        # Cerramos conexión
        if conn and conn.is_connected():
            cursor.close()
            conn.close()