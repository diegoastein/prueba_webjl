import json
import os
import re

def sanitizar_telefono(tel):
    # Remueve todo excepto números y el signo +
    return re.sub(r'[^\d+]', '', tel)

def aplicar():
    config_file = 'configuracion_web.json'
    
    if not os.path.exists(config_file):
        print(f"Error: No se encontró el archivo '{config_file}'.")
        print("Por favor, completá los campos en el Configurador Web y guardá/descargá el archivo JSON en el directorio raíz.")
        return False

    with open(config_file, 'r', encoding='utf-8') as f:
        config = json.load(f)

    # Autogenerar el link de teléfono si no viene explícito
    if 'EMPRESA_TELEFONO_LINK' not in config or not config['EMPRESA_TELEFONO_LINK']:
        config['EMPRESA_TELEFONO_LINK'] = sanitizar_telefono(config.get('EMPRESA_TELEFONO', ''))

    # Autogenerar el nombre con salto de línea si no existe (para la web clau Hero)
    if 'EMPRESA_NOMBRE_HTML' not in config or not config['EMPRESA_NOMBRE_HTML']:
        nombre = config.get('EMPRESA_NOMBRE', 'CONSTRUCTORA')
        # Intentar partir el nombre a la mitad para que quede en dos líneas
        palabras = nombre.split()
        if len(palabras) > 1:
            mitad = len(palabras) // 2
            config['EMPRESA_NOMBRE_HTML'] = " ".join(palabras[:mitad]) + "<br>" + " ".join(palabras[mitad:])
        else:
            config['EMPRESA_NOMBRE_HTML'] = nombre

    # Procesar agy/index.template.html -> agy/index.html
    agy_template_path = 'agy/index.template.html'
    agy_output_path = 'agy/index.html'
    if os.path.exists(agy_template_path):
        with open(agy_template_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for k, v in config.items():
            content = content.replace(f"{{{{{k}}}}}", str(v))
        
        with open(agy_output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("-> Web 'agy/index.html' actualizada exitosamente.")
    else:
        print("Error: No se encontró la plantilla 'agy/index.template.html'.")

    # Procesar clau/index.template.html -> clau/index.html
    clau_template_path = 'clau/index.template.html'
    clau_output_path = 'clau/index.html'
    if os.path.exists(clau_template_path):
        with open(clau_template_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        for k, v in config.items():
            content = content.replace(f"{{{{{k}}}}}", str(v))
        
        with open(clau_output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("-> Web 'clau/index.html' actualizada exitosamente.")
    else:
        print("Error: No se encontró la plantilla 'clau/index.template.html'.")

    print("\n¡Proceso de actualización completado!")
    return True

if __name__ == '__main__':
    aplicar()
