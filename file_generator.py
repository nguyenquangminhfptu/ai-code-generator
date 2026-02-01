import os
from pathlib import Path
from config import (
    BASE_PACKAGE,
    PROJECT_ROOT,
    SOURCE_DIR,
    PACKAGE_MAPPING,
    OVERWRITE_EXISTING,
    CREATE_BACKUP
)

class FileGenerationError(Exception):
    """Exception raised when file generation fails."""
    pass

def write_files(files: list) -> dict:
    """
    Write parsed files to disk.
    
    Args:
        files: List of dicts with 'path', 'type', 'content'
    
    Returns:
        Dict with 'created', 'skipped', 'errors' lists
    """
    project_root = Path(__file__).parent / PROJECT_ROOT
    results = {
        'created': [],
        'skipped': [],
        'errors': []
    }
    
    for file_dict in files:
        try:
            path = file_dict['path']
            content = file_dict['content']
            
            # Resolve full path
            full_path = project_root / path
            
            # Check if exists
            if full_path.exists() and not OVERWRITE_EXISTING:
                results['skipped'].append(str(path))
                continue
            
            # Create backup if exists
            if full_path.exists() and CREATE_BACKUP:
                backup_path = full_path.with_suffix(full_path.suffix + '.bak')
                full_path.rename(backup_path)
            
            # Create directories
            full_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Write file
            full_path.write_text(content, encoding='utf-8')
            results['created'].append(str(path))
            
        except Exception as e:
            results['errors'].append(f"{path}: {str(e)}")
    
    return results


def get_package_path(file_type: str, entity_name: str) -> str:
    """
    Get full package path for a file type.
    
    Args:
        file_type: Type of file (entity, repository, etc.)
        entity_name: Name of the entity
    
    Returns:
        Full package path as string
    """
    package_name = PACKAGE_MAPPING.get(file_type, "")
    return f"{BASE_PACKAGE}.{package_name}"


def construct_file_path(file_type: str, class_name: str) -> str:
    """
    Construct full file path for a Java class.
    
    Args:
        file_type: Type of file (entity, repository, etc.)
        class_name: Name of the Java class
    
    Returns:
        Relative path from project root
    """
    package_name = PACKAGE_MAPPING.get(file_type, "")
    package_path = f"{BASE_PACKAGE}.{package_name}".replace(".", "/")
    
    return f"{SOURCE_DIR}/{package_path}/{class_name}.java"
