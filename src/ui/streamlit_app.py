"""Streamlit UI for federated RAG system."""
import streamlit as st
import time
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.orchestrator.orchestrator import FederatedRAGOrchestrator
from src.utils.config_loader import load_config

st.set_page_config(page_title="Federated RAG System", layout="wide")

# Initialize
if "config" not in st.session_state:
    st.session_state.config = load_config()
    st.session_state.orchestrator = FederatedRAGOrchestrator(st.session_state.config)

st.title("🔍 Federated RAG Query System")
st.markdown("Natural language to SQL across multiple databases")

# Query input
query = st.text_input("Enter your query:", placeholder="Show total revenue by region in 2023")

if st.button("Run Query") and query:
    with st.spinner("Processing..."):
        start_time = time.time()
        
        try:
            result = st.session_state.orchestrator.run(query)
            latency_ms = (time.time() - start_time) * 1000
            
            # Display results
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Intent")
                st.json(result.get("intent", {}))
                
                st.subheader("Retrieved Schemas")
                for schema in result.get("schemas", []):
                    st.text(f"Source: {schema.get('source')}, Table: {schema.get('table')}")
            
            with col2:
                st.subheader("Generated SQL")
                for source, query_info in result.get("sql_queries", {}).items():
                    st.code(query_info.get("sql", ""), language="sql")
                
                st.subheader("Validation")
                validation = result.get("validation_results", {})
                if validation.get("valid"):
                    st.success("✓ SQL validated")
                else:
                    st.error("✗ Validation failed")
                    for issue in validation.get("issues", []):
                        st.warning(issue)
            
            st.subheader("Results")
            
            # Show execution results as dataframes
            exec_results = result.get("execution_results", {})
            for source, data in exec_results.items():
                if source != "federated" and not isinstance(data, dict) or not data.get("error"):
                    st.write(f"**{source}:**")
                    if hasattr(data, 'to_dict'):  # It's a DataFrame
                        st.dataframe(data)
                    else:
                        st.write(data)
            
            # Show composed summary
            if result.get("final_output"):
                st.write("**Summary:**")
                st.write(result.get("final_output"))
            
            st.metric("Latency", f"{latency_ms:.0f} ms")
            
        except Exception as e:
            st.error(f"Error: {str(e)}")
