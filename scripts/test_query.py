#!/usr/bin/env python3
"""Test a single query through the system."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.orchestrator.orchestrator import FederatedRAGOrchestrator
from src.utils.config_loader import load_config
import json


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/test_query.py 'your query here'")
        sys.exit(1)
    
    query = sys.argv[1]
    
    print(f"🔍 Testing query: {query}")
    print("=" * 60)
    
    config = load_config()
    orchestrator = FederatedRAGOrchestrator(config)
    
    try:
        result = orchestrator.run(query)
        
        print("\n📋 Intent:")
        print(json.dumps(result.get("intent", {}), indent=2))
        
        print("\n📚 Retrieved Schemas:")
        for schema in result.get("schemas", []):
            print(f"  - {schema.get('source')}.{schema.get('table')}")
        
        print("\n💾 Generated SQL:")
        for source, query_info in result.get("sql_queries", {}).items():
            print(f"\n  {source}:")
            print(f"  {query_info.get('sql', 'N/A')}")
        
        print("\n✅ Validation:")
        validation = result.get("validation_results", {})
        if validation.get("valid"):
            print("  ✓ SQL is valid")
        else:
            print("  ✗ Validation failed:")
            for issue in validation.get("issues", []):
                print(f"    - {issue}")
        
        print("\n📊 Execution Results:")
        exec_results = result.get("execution_results", {})
        for source, data in exec_results.items():
            if source != "federated":
                print(f"\n  {source}:")
                if isinstance(data, dict) and "error" in data:
                    print(f"    Error: {data['error']}")
                elif hasattr(data, 'to_string'):
                    print(data.to_string(index=False))
                else:
                    print(f"    {data}")
        
        print("\n💬 Summary:")
        print(result.get("final_output", "No summary"))
        
        print("\n" + "=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
