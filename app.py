import streamlit as st
import numpy as np
import eigen_solver

# Set page config
st.set_page_config(
    page_title="EigenSolver Pro",
    page_icon="🔮",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Custom CSS for "Cool" look
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: #ffffff;
    }
    
    /* Inputs */
    .stNumberInput input {
        background-color: rgba(255, 255, 255, 0.1);
        color: white;
        border: 1px solid #764ba2;
        border-radius: 5px;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(to right, #667db6, #0082c8, #0082c8, #667db6);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 24px;
        font-weight: bold;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 15px rgba(0, 130, 200, 0.7);
    }
    
    /* Cards/Containers */
    .css-1r6slb0 {
        background-color: rgba(0, 0, 0, 0.3);
        border-radius: 10px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Headers */
    h1, h2, h3 {
        font-family: 'Helvetica Neue', sans-serif;
        background: -webkit-linear-gradient(#eee, #333);
        -webkit-background-clip: text;
        text-shadow: 0 0 10px rgba(255,255,255,0.3);
    }
    
    /* Matrix Input Styling */
    div[data-testid="stHorizontalBlock"] {
        align-items: center;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔮 EigenSolver Pro")
st.markdown("### Interactive Eigenvalue & Eigenvector Calculator")
st.markdown("Enter your matrix dimensions and values below to discover its spectral properties.")

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    dimension = st.slider("Matrix Dimension (N x N)", min_value=2, max_value=5, value=2)
    st.info("Currently supports up to 5x5 matrices for optimal visualization.")

# Matrix Input
st.subheader(f"Input {dimension}x{dimension} Matrix")

# Create a form for the matrix
with st.form("matrix_form"):
    matrix_grid = []
    for i in range(dimension):
        cols = st.columns(dimension)
        row_inputs = []
        for j, col in enumerate(cols):
            with col:
                val = st.number_input(
                    f"a_{i+1}{j+1}",
                    value=0.0,
                    step=1.0,
                    key=f"cell_{i}_{j}",
                    label_visibility="collapsed"
                )
                row_inputs.append(val)
        matrix_grid.append(row_inputs)
    
    submitted = st.form_submit_button("Calculate Eigen Properties")

if submitted:
    with st.spinner("Calculating spectral properties..."):
        # Call the solver
        result = eigen_solver.get_eigen_properties(matrix_grid)
        
        if result["status"] == "success":
            st.success("Calculation Successful!")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 🧬 Eigenvalues")
                for i, val in enumerate(result["eigenvalues"]):
                    st.code(f"λ_{i+1} = {val:.4f}")
            
            with col2:
                st.markdown("### 📐 Eigenvectors")
                vectors = result["eigenvectors"]
                for i in range(vectors.shape[1]):
                    vec = vectors[:, i]
                    formatted_vec = "[\n" + "\n".join([f"  {v:.4f}" for v in vec]) + "\n]"
                    st.text_area(f"v_{i+1}", formatted_vec, height=100)
            
            # Visualization (Optional - simple heatmap of the matrix)
            st.markdown("### 📊 Matrix Visualization")
            st.write("Heatmap of the input matrix:")
            st.bar_chart(np.array(matrix_grid))
            
        else:
            st.error(f"Error: {result['message']}")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>Designed by Team 5</div>",
    unsafe_allow_html=True
)
