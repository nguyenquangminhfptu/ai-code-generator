import re
import xml.etree.ElementTree as ET

class ParseError(Exception):
    """Exception raised when parsing LLM output fails."""
    pass

def parse_llm_output(text: str) -> list:
    """
    Parse LLM output in XML format to extract file information.
    
    Expected format:
    <file path="..." type="...">
    <![CDATA[
    ... code content ...
    ]]>
    </file>
    
    Returns list of dicts with 'path', 'type', and 'content'
    """
    files = []
    
    # Find all <file> blocks
    file_pattern = r'<file\s+path="([^"]+)"\s+type="([^"]+)">(.*?)</file>'
    matches = re.findall(file_pattern, text, re.DOTALL)
    
    for path, file_type, content_block in matches:
        # Extract content from CDATA
        cdata_pattern = r'<!\[CDATA\[(.*?)\]\]>'
        cdata_match = re.search(cdata_pattern, content_block, re.DOTALL)
        
        if cdata_match:
            content = cdata_match.group(1).strip()
        else:
            # Try without CDATA
            content = content_block.strip()
        
        files.append({
            'path': path,
            'type': file_type,
            'content': content
        })
    
    if not files:
        raise ParseError("No files found in LLM output")
    
    return files


def validate_parsed_output(files: list) -> bool:
    """Validate that parsed files have required fields."""
    for file_dict in files:
        if 'path' not in file_dict or not file_dict['path']:
            return False
        if 'content' not in file_dict or not file_dict['content']:
            return False
    return True
