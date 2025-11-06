#!/usr/bin/env python3
"""Build vector index from database schemas."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.retriever.index_builder import IndexBuilder
from src.utils.config_loader import load_config, load_db_sources


def main():
    print("🔍 Building vector index from database schemas...")
    
    # Load configurations
    config = load_config()
    db_sources = load_db_sources()
    
    # Build index
    builder = IndexBuilder(config)
    
    try:
        builder.build_index(db_sources["sources"])
        print("✅ Vector index built successfully!")
        print(f"📁 Index saved to: {config['vector_store']['persist_directory']}")
    except Exception as e:
        print(f"❌ Error building index: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
