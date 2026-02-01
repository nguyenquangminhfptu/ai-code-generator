# Agent Configuration
# Edit these values for your project

BASE_PACKAGE = "com.example.app"  # ← Change this to your package

PROJECT_ROOT = ".."  # Relative to agent folder
SOURCE_DIR = "src/main/java"

# Package mapping - customize for your project structure
PACKAGE_MAPPING = {
    "entity": "entity",        # or "model", "domain"
    "repository": "repository",
    "service": "service",
    "controller": "controller",
    "dto": "dto",
    "config": "config",
}

# File generation
OVERWRITE_EXISTING = False
CREATE_BACKUP = True
