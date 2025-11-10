"""
Script de ingesta de datos desde Kaggle
Descarga el dataset de precios de casas y lo almacena en data/raw
"""

import os
import shutil
from pathlib import Path
import kagglehub

def setup_directories():
    """
    Crea la estructura de directorios necesaria para almacenar los datos
    """
    # Obtener la ruta raíz del proyecto (3 niveles arriba desde este script)
    project_root = Path(__file__).resolve().parents[2]
    
    # Crear directorio data/raw si no existe
    raw_data_path = project_root / "data" / "raw"
    raw_data_path.mkdir(parents=True, exist_ok=True)
    
    return project_root, raw_data_path

def download_dataset():
    """
    Descarga el dataset desde Kaggle usando kagglehub
    """
    print("Iniciando descarga del dataset desde Kaggle...")
    try:
        # Descargar la última versión del dataset
        path = kagglehub.dataset_download("shree1992/housedata")
        print(f"Dataset descargado exitosamente en: {path}")
        return path
    except Exception as e:
        print(f"Error al descargar el dataset: {e}")
        raise

def copy_data_to_raw(source_path, destination_path):
    """
    Copia los archivos descargados al directorio data/raw del proyecto
    """
    print(f"\nCopiando archivos desde {source_path} a {destination_path}...")
    
    source = Path(source_path)
    
    try:
        # Copiar todos los archivos del directorio de origen
        for item in source.iterdir():
            if item.is_file():
                dest_file = destination_path / item.name
                shutil.copy2(item, dest_file)
                print(f"✓ Copiado: {item.name}")
            elif item.is_dir():
                dest_dir = destination_path / item.name
                shutil.copytree(item, dest_dir, dirs_exist_ok=True)
                print(f"✓ Copiado directorio: {item.name}")
        
        print(f"\n✅ Todos los archivos han sido copiados exitosamente a {destination_path}")
        
    except Exception as e:
        print(f"❌ Error al copiar archivos: {e}")
        raise

def list_downloaded_files(path):
    """
    Lista los archivos descargados en el directorio data/raw
    """
    print(f"\nArchivos disponibles en {path}:")
    print("-" * 50)
    
    for item in Path(path).iterdir():
        if item.is_file():
            size = item.stat().st_size / (1024 * 1024)  # Tamaño en MB
            print(f"  📄 {item.name} ({size:.2f} MB)")
        elif item.is_dir():
            print(f"  📁 {item.name}/")
    print("-" * 50)

def main():
    """
    Función principal que ejecuta el proceso completo de ingesta
    """
    print("=" * 60)
    print("PROCESO DE INGESTA DE DATOS - KAGGLE DATASET")
    print("Dataset: shree1992/housedata")
    print("=" * 60)
    
    try:
        # 1. Configurar directorios
        project_root, raw_data_path = setup_directories()
        print(f"\n📁 Directorio del proyecto: {project_root}")
        print(f"📁 Directorio de datos raw: {raw_data_path}")
        
        # 2. Descargar dataset desde Kaggle
        kaggle_path = download_dataset()
        
        # 3. Copiar datos a data/raw
        copy_data_to_raw(kaggle_path, raw_data_path)
        
        # 4. Listar archivos descargados
        list_downloaded_files(raw_data_path)
        
        print("\n✅ ¡Proceso de ingesta completado exitosamente!")
        print(f"Los datos están disponibles en: {raw_data_path}")
        
    except Exception as e:
        print(f"\n❌ Error durante el proceso de ingesta: {e}")
        raise

if __name__ == "__main__":
    main()