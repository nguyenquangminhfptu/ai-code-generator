import os
from pathlib import Path

def scan_repo(root: str) -> str:
    """Scan repository and return text representation of structure and files."""
    root_path = Path(root)
    output = []
    
    # Extensions to include - focus on source code only
    extensions = {".java", ".xml", ".properties"}
    # Dirs to exclude
    exclude_dirs = {".git", ".idea", "target", "__pycache__", ".venv", ".mvn", ".github", "node_modules", "brain"}

    output.append(f"Repository Structure (Root: {root})")
    output.append("=" * 40)

    for current_root, dirs, files in os.walk(root):
        # Filter directories in-place
        dirs[:] = [d for d in dirs if d not in exclude_dirs]
        
        for file in files:
            file_path = Path(current_root) / file
            if file_path.suffix in extensions or file in {".env", "Dockerfile"}:
                try:
                    relative_path = file_path.relative_to(root_path)
                    content = file_path.read_text(encoding='utf-8', errors='replace')
                    
                    output.append(f"\nFILE: {relative_path}")
                    output.append("-" * 20)
                    output.append(content)
                    output.append("-" * 20)
                except Exception as e:
                    output.append(f"Error reading {file_path}: {e}")

    return "\n".join(output)
