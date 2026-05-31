import csv
import re

# 1. Estructura para validar correos
PATRON_EMAIL = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# Conjunto de datos
CONJUNTO_DATOS = "data/registros_muestra.csv"

def ejecutar_pruebas_de_calidad():
    print("--- INICIANDO ESCANEO DE SEGURIDAD Y LIMPIEZA DE DATOS ---")
    
    total_registros = 0
    errores_encontrados = 0
    
    try:
        # 2. Lectura dinámica del archivo 
        with open(CONJUNTO_DATOS, mode='r', encoding='utf-8') as archivo:
            lector_csv = csv.DictReader(archivo)
            
            for fila in lector_csv:
                total_registros += 1
                id_usuario = fila["id"]
                nombre_usuario = fila["nombre"]
                email_usuario = fila["email"]
                
                # 3. Validación con RegEx
                if not re.match(PATRON_EMAIL, email_usuario):
                    print(f"[ERROR CRÍTICO] ID {id_usuario} ({nombre_usuario}): El correo '{email_usuario}' tiene un formato inválido.")
                    errores_encontrados += 1
                else:
                    print(f"[PASSED] ID {id_usuario}: Formato correcto.")
                    
        # 4. Módulo de Analíticas e Indicadores de Calidad
        registros_limpios = total_registros - errores_encontrados
        porcentaje_calidad = (registros_limpios / total_registros) * 100 if total_registros > 0 else 0
        
        print("\n--- RESUMEN DE LA PRUEBA ---")
        print(f"Total de registros analizados: {total_registros}")
        print(f"Registros íntegros (Limpios):  {registros_limpios}")
        print(f"Registros corruptos detectados: {errores_encontrados}")
        print(f"\nPorcentaje de calidad:       {porcentaje_calidad:.2f}%")

    except FileNotFoundError:
        print(f"[ERROR] No se encontró el archivo de datos en la ruta: {CONJUNTO_DATOS}")
    except Exception as e:
        print(f"[ERROR INESPERADO] {e}")

# Ejecutar el script automatizado
if __name__ == "__main__":
    ejecutar_pruebas_de_calidad()