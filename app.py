import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Enterprise CSV Extractor", layout="wide", page_icon="📊")

def clear_state():
    for key in ['final_df', 'total_rows', 'valid_files', 'dups']:
        if key in st.session_state:
            del st.session_state[key]

st.title("📊 Enterprise CSV Column Extractor")
st.markdown("""
Extract specific columns across multiple large CSV files simultaneously. 
Engineered for scale (20-30 Lakhs rows) and batch processing 30-40+ files.
""")

st.sidebar.header("1. Upload Files")
uploaded_files = st.sidebar.file_uploader("Select 30-40+ CSV sheets", type=['csv'], accept_multiple_files=True, on_change=clear_state)

if uploaded_files:
    # Get columns from the first valid file
    columns = []
    for f in uploaded_files:
        try:
            f.seek(0)
            sample_df = pd.read_csv(f, nrows=0)
            columns = sample_df.columns.tolist()
            if columns: break
        except Exception: 
            continue
            
    if not columns:
        st.error("Could not read columns from files.")
        st.stop()
        
    st.sidebar.header("2. Configure Extraction")
    primary_col = st.sidebar.selectbox("Primary Column (e.g., Order ID)", options=columns, on_change=clear_state)
    
    default_idx = 1 if len(columns) > 1 else 0
    secondary_col = st.sidebar.selectbox("Secondary Column (e.g., Phone)", options=columns, index=default_idx, on_change=clear_state)
    
    st.sidebar.header("3. Filters & Options")
    
    # Toggling whether the user wants to skip blank Primary IDs
    skip_blanks = st.sidebar.checkbox("Skip rows with blank Primary Column", value=True, on_change=clear_state, 
        help="If unchecked, even blank cells will be carried over to export.")
    
    remove_duplicates = st.sidebar.checkbox("Remove duplicate rows in final export", value=True, on_change=clear_state,
        help="Will ensure every order/phone pairing is exported uniquely")
    
    if st.sidebar.button("🚀 Run Batch Extraction", type="primary", use_container_width=True):
        clear_state() # Ensure previous runs are cleanly removed
        all_data = []
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        total_rows = 0
        valid_files = 0
        start_t = time.time()
        
        for i, file in enumerate(uploaded_files):
            status_text.text(f"Processing '{file.name}' ({i+1}/{len(uploaded_files)})...")
            try:
                # Reset pointer just in case
                file.seek(0)
                # Check columns existence efficiently without loading file
                f_cols = pd.read_csv(file, nrows=0).columns.tolist()
                
                if primary_col in f_cols and secondary_col in f_cols:
                    file.seek(0)
                    # For millions of rows, 'usecols' guarantees minimal RAM footprint during loading
                    df = pd.read_csv(file, usecols=[primary_col, secondary_col], dtype=str)
                    total_rows += len(df)
                    
                    # Applying skip blanks filter if selected
                    if skip_blanks:
                        df = df.dropna(subset=[primary_col])
                        df = df[df[primary_col].str.strip() != '']
                        
                    all_data.append(df)
                    valid_files += 1
                else:
                    st.toast(f"Skipping {file.name}: Minimum columns missing.", icon="⚠️")
            except Exception as e:
                st.toast(f"Error reading {file.name}: {e}", icon="❌")
                
            progress_bar.progress((i + 1) / len(uploaded_files))
            
        if all_data:
            with st.spinner("Merging & Optimizing final dataset..."):
                final_df = pd.concat(all_data, ignore_index=True)
                
                dups_count = 0
                if remove_duplicates:
                    pre_len = len(final_df)
                    final_df = final_df.drop_duplicates()
                    dups_count = pre_len - len(final_df)
                    
            status_text.success(f"Processing complete! ({time.time()-start_t:.2f}s)")
            
            # Save to session states to persist the dataset during download or re-render
            st.session_state['final_df'] = final_df
            st.session_state['total_rows'] = total_rows
            st.session_state['valid_files'] = valid_files
            st.session_state['dups'] = dups_count
            
        else:
            status_text.error("No valid data was extracted. Please ensure files matched criteria.")

# Outside the button, this will safely persist for User to download without data rerunning
if 'final_df' in st.session_state:
    st.markdown("---")
    st.subheader("Results Dashboard")
    
    # Production-grade Metric tracking
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Valid Sheets Extracted", f"{st.session_state['valid_files']}")
    m2.metric("Total Scanned Rows", f"{st.session_state['total_rows']:,}")
    m3.metric("Final Export Rows", f"{len(st.session_state['final_df']):,}")
    m4.metric("Duplicates Handled", f"{st.session_state['dups']:,}")
    
    st.write("Preview of aggregated data (Top 100 rows):")
    st.dataframe(st.session_state['final_df'].head(100), use_container_width=True)
    
    # Caching the memory allocation of download
    @st.cache_data
    def convert_df(df):
        return df.to_csv(index=False).encode('utf-8')
        
    with st.spinner("Encoding download manifest..."):
        csv_bytes = convert_df(st.session_state['final_df'])
    
    st.download_button(
        label="📥 Download Batched CSV",
        data=csv_bytes,
        file_name="bulk_extraction_export.csv",
        mime="text/csv",
        type="primary",
        use_container_width=True
    )
elif uploaded_files:
    st.info("👈 Please use the 'Run Batch Extraction' button on the Sidebar to process your configuration.")
