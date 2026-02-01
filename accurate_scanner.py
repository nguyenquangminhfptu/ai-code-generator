"""
Accurate project scanner using file-based analysis instead of LLM.
Extracts real class names from Java files.
"""

import re
from pathlib import Path
from typing import Dict, List

def scan_java_files(project_root: str = "..") -> Dict[str, List[str]]:
    """
    Scan Java files and extract actual class names.
    Returns dict with entities, repositories, services, controllers.
    """
    root_path = Path(project_root)
    src_path = root_path / "src" / "main" / "java"
    
    result = {
        'entities': [],
        'repositories': [],
        'services': [],
        'controllers': [],
        'configs': []
    }
    
    if not src_path.exists():
        return result
    
    # Scan all .java files
    for java_file in src_path.rglob("*.java"):
        try:
            content = java_file.read_text(encoding='utf-8')
            
            # Extract class name
            class_match = re.search(r'public\s+class\s+(\w+)', content)
            if not class_match:
                continue
            
            class_name = class_match.group(1)
            
            # Categorize based on annotations or naming
            if '@Entity' in content or class_name.endswith('Entity'):
                result['entities'].append(class_name)
            elif 'Repository' in class_name or 'extends JpaRepository' in content:
                result['repositories'].append(class_name)
            elif '@Service' in content or class_name.endswith('Service'):
                result['services'].append(class_name)
            elif '@Controller' in content or '@RestController' in content or class_name.endswith('Controller'):
                result['controllers'].append(class_name)
            elif '@Configuration' in content or class_name.endswith('Config'):
                result['configs'].append(class_name)
                
        except Exception as e:
            continue
    
    return result


def get_project_stats() -> Dict:
    """Get accurate project statistics."""
    classes = scan_java_files()
    
    return {
        'total_entities': len(classes['entities']),
        'total_repositories': len(classes['repositories']),
        'total_services': len(classes['services']),
        'total_controllers': len(classes['controllers']),
        'total_configs': len(classes['configs']),
        'classes': classes
    }


def format_project_summary() -> str:
    """Generate accurate text summary from actual files."""
    stats = get_project_stats()
    classes = stats['classes']
    
    summary = "PROJECT STRUCTURE (Actual Files)\n"
    summary += "=" * 40 + "\n\n"
    
    summary += f"📊 Statistics:\n"
    summary += f"   • Entities: {stats['total_entities']}\n"
    summary += f"   • Repositories: {stats['total_repositories']}\n"
    summary += f"   • Services: {stats['total_services']}\n"
    summary += f"   • Controllers: {stats['total_controllers']}\n"
    summary += f"   • Configs: {stats['total_configs']}\n\n"
    
    if classes['entities']:
        summary += f"📦 Entities:\n"
        for entity in sorted(classes['entities']):
            summary += f"   • {entity}\n"
        summary += "\n"
    
    if classes['repositories']:
        summary += f"🗄️  Repositories:\n"
        for repo in sorted(classes['repositories']):
            summary += f"   • {repo}\n"
        summary += "\n"
    
    if classes['services']:
        summary += f"⚙️  Services:\n"
        for service in sorted(classes['services']):
            summary += f"   • {service}\n"
        summary += "\n"
    
    if classes['controllers']:
        summary += f"🎮 Controllers:\n"
        for controller in sorted(classes['controllers']):
            summary += f"   • {controller}\n"
        summary += "\n"
    
    return summary
