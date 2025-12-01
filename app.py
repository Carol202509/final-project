"""
Sorting Algorithms Visualizer - Streamlit Web Application
A web-based interactive sorting algorithm visualizer with step-by-step controls.
"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np
import pandas as pd
import random
import time

from algorithms import bubble_sort, quick_sort, merge_sort, insertion_sort, selection_sort

# Page configuration
st.set_page_config(
    page_title="Sorting Algorithms Visualizer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Algorithm mapping
ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Quick Sort": quick_sort,
    "Merge Sort": merge_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort
}

# Algorithm descriptions
ALGORITHM_INFO = {
    "Bubble Sort": {
        "time_best": "O(n)",
        "time_avg": "O(n²)",
        "time_worst": "O(n²)",
        "space": "O(1)",
        "description": "Repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order."
    },
    "Quick Sort": {
        "time_best": "O(n log n)",
        "time_avg": "O(n log n)",
        "time_worst": "O(n²)",
        "space": "O(log n)",
        "description": "Divides array into smaller sub-arrays based on a pivot element, then recursively sorts the sub-arrays."
    },
    "Merge Sort": {
        "time_best": "O(n log n)",
        "time_avg": "O(n log n)",
        "time_worst": "O(n log n)",
        "space": "O(n)",
        "description": "Divides array into halves, recursively sorts them, then merges the sorted halves."
    },
    "Insertion Sort": {
        "time_best": "O(n)",
        "time_avg": "O(n²)",
        "time_worst": "O(n²)",
        "space": "O(1)",
        "description": "Builds the sorted array one item at a time by inserting each element into its correct position."
    },
    "Selection Sort": {
        "time_best": "O(n²)",
        "time_avg": "O(n²)",
        "time_worst": "O(n²)",
        "space": "O(1)",
        "description": "Finds the minimum element and swaps it with the first unsorted element."
    }
}


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if 'array' not in st.session_state:
        st.session_state.array = []
    if 'steps' not in st.session_state:
        st.session_state.steps = []
    if 'current_step' not in st.session_state:
        st.session_state.current_step = -1
    if 'is_playing' not in st.session_state:
        st.session_state.is_playing = False
    if 'algorithm' not in st.session_state:
        st.session_state.algorithm = "Bubble Sort"
    if 'data_type' not in st.session_state:
        st.session_state.data_type = "Random"


def generate_array(size, data_type="Random", min_val=1, max_val=100):
    """Generate an array based on the specified data type."""
    if data_type == "Random":
        return random.sample(range(min_val, min_val + size * 5), size)
    elif data_type == "Nearly Sorted":
        # Create sorted array, then swap 10% of elements
        arr = list(range(min_val, min_val + size))
        num_swaps = max(1, size // 10)
        for _ in range(num_swaps):
            i, j = random.randint(0, size-1), random.randint(0, size-1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    else:  # Reversed
        return list(range(min_val + size - 1, min_val - 1, -1))


def create_bar_chart(arr, comparing=None, swapped=None, sorted_idx=None, 
                     comparisons=0, operations=0, step_num=0, total_steps=0):
    """Create a Plotly bar chart for visualization."""
    comparing = comparing or []
    swapped = swapped or []
    sorted_idx = sorted_idx or set()
    
    # Determine colors for each bar
    colors = []
    swapped_set = set(swapped) if swapped else set()
    comparing_set = set(comparing) if comparing else set()
    
    for i in range(len(arr)):
        if i in swapped_set:
            colors.append('#e74c3c')  # Red - swapping
        elif i in comparing_set:
            colors.append('#f39c12')  # Orange - comparing
        elif i in sorted_idx:
            colors.append('#2ecc71')  # Green - sorted
        else:
            colors.append('#3498db')  # Blue - unsorted
    
    # Create bar chart
    fig = go.Figure(data=[
        go.Bar(
            x=list(range(len(arr))),
            y=arr,
            marker=dict(
                color=colors,
                line=dict(color='black', width=1)
            ),
            text=arr,  # Show only values on bars
            textposition='outside',
            textfont=dict(size=12, color='black'),
            hovertemplate='Index: %{x}<br>Value: %{y}<extra></extra>'
        )
    ])
    
    # Add index annotations below each bar
    for i in range(len(arr)):
        fig.add_annotation(
            x=i,
            y=0,
            text=str(i),
            showarrow=False,
            yshift=-20,
            font=dict(size=11, color='black')
        )
    
    # Update layout
    fig.update_layout(
        title={
            'text': f'Sorting Algorithm Visualization - {st.session_state.algorithm}',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 22, 'color': '#2c3e50'}
        },
        xaxis_title="",  # Remove x-axis title
        yaxis_title="",  # Remove y-axis title
        height=600,
        showlegend=False,
        plot_bgcolor='white',  # Changed from grey to white
        paper_bgcolor='white',
        xaxis=dict(
            showgrid=False,
            showticklabels=False,  # Hide x-axis tick labels
            showline=False  # Hide x-axis line
        ),
        yaxis=dict(
            showgrid=False,  # Hide grid lines
            showticklabels=False,  # Hide y-axis tick labels
            showline=False  # Hide y-axis line
        ),
            margin=dict(l=130, r=230, t=100, b=160),
    )
    
    # Add annotations for statistics
    fig.add_annotation(
        text=f"<b>Comparisons:</b> {comparisons}",
        xref="paper", yref="paper",
        x=1.18, y=1.02,
        showarrow=False,
        bgcolor="wheat",
        bordercolor="black",
        borderwidth=1,
        font=dict(size=16, color='black'),
        align="right",
        xanchor="right",
        yanchor="top"
    )
    
    fig.add_annotation(
        text=f"<b>Swaps:</b> {operations}",
        xref="paper", yref="paper",
        x=1.18, y=0.92,
        showarrow=False,
        bgcolor="wheat",
        bordercolor="black",
        borderwidth=1,
        font=dict(size=16, color='black'),
        align="right",
        xanchor="right",
        yanchor="top"
    )
    
    fig.add_annotation(
        text=f"<b>Step:</b> {step_num} / {total_steps}",
        xref="paper", yref="paper",
        x=1.18, y=0.82,
        showarrow=False,
        bgcolor="lightblue",
        bordercolor="black",
        borderwidth=1,
        font=dict(size=16, color='black'),
        align="right",
        xanchor="right",
        yanchor="top"
    )
    
    # Add color legend annotations at the bottom
    fig.add_annotation(
        text="🟦 <b>Blue:</b> Unsorted",
        xref="paper", yref="paper",
        x=0.05, y=-0.22,
        showarrow=False,
        font=dict(size=16, color='black'),
        align="left",
        xanchor="left",
        yanchor="top"
    )
    
    fig.add_annotation(
        text="🟧 <b>Orange:</b> Comparing",
        xref="paper", yref="paper",
        x=0.30, y=-0.22,
        showarrow=False,
        font=dict(size=16, color='black'),
        align="left",
        xanchor="left",
        yanchor="top"
    )
    
    fig.add_annotation(
        text="🟥 <b>Red:</b> Swapping",
        xref="paper", yref="paper",
        x=0.60, y=-0.22,
        showarrow=False,
        font=dict(size=16, color='black'),
        align="left",
        xanchor="left",
        yanchor="top"
    )
    
    fig.add_annotation(
        text="🟩 <b>Green:</b> Sorted",
        xref="paper", yref="paper",
        x=0.85, y=-0.22,
        showarrow=False,
        font=dict(size=16, color='black'),
        align="left",
        xanchor="left",
        yanchor="top"
    )
    
    return fig


def generate_steps():
    """Generate all sorting steps."""
    if not st.session_state.steps:
        algorithm_func = ALGORITHMS[st.session_state.algorithm]
        st.session_state.steps = list(algorithm_func(st.session_state.array))
        st.session_state.current_step = -1


def reset_visualization():
    """Reset the visualization."""
    st.session_state.steps = []
    st.session_state.current_step = -1
    st.session_state.is_playing = False


@st.dialog("Play All Animation", width="large")
def play_all_dialog(speed):
    """Run the Play All animation in a dialog window."""
    generate_steps()
    
    # Create placeholder for animation
    animation_chart = st.empty()
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    total_steps = len(st.session_state.steps)
    
    for i in range(st.session_state.current_step + 1, total_steps):
        st.session_state.current_step = i
        arr, comparing, swapped, sorted_idx, comparisons, operations = st.session_state.steps[i]
        
        # Update visualization
        fig = create_bar_chart(arr, comparing, swapped, sorted_idx, 
                              comparisons, operations, i + 1, total_steps)
        animation_chart.plotly_chart(fig, use_container_width=True)
        
        # Update progress
        progress = (i + 1) / total_steps
        progress_bar.progress(progress)
        status_text.text(f"Step {i + 1} / {total_steps}")
        
        # Delay based on speed
        time.sleep(1 / speed)
    
    status_text.success("✅ Sorting Complete!")
    
    if st.button("Close", use_container_width=True):
        st.rerun()


def run_performance_mode():
    """Performance comparison mode for Big O analysis"""
    st.markdown("### Compare Algorithm Performance with Large Datasets")
    
    st.info("📈 This mode runs algorithms on large datasets (100-10,000 elements) with different data patterns to demonstrate Big O complexity.")
    
    # Configuration
    col1, col2, col3 = st.columns(3)
    
    with col1:
        test_sizes = st.multiselect(
            "Select array sizes to test:",
            options=[100, 500, 1000, 2000, 5000, 10000],
            default=[100, 500, 1000, 2000]
        )
    
    with col2:
        selected_algorithms = st.multiselect(
            "Select algorithms to compare:",
            options=list(ALGORITHMS.keys()),
            default=["Bubble Sort", "Quick Sort", "Merge Sort"]
        )
    
    with col3:
        data_types = st.multiselect(
            "Select data patterns:",
            options=["Random", "Nearly Sorted", "Reversed"],
            default=["Random", "Nearly Sorted", "Reversed"]
        )
    
    num_trials = st.slider("Number of trials (for averaging):", 1, 5, 3)
    
    if st.button("🚀 Run Performance Test", type="primary"):
        if not test_sizes or not selected_algorithms or not data_types:
            st.error("Please select at least one array size, algorithm, and data pattern!")
            return
        
        # Store results by data type
        all_results = {data_type: {} for data_type in data_types}
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        total_tests = len(test_sizes) * len(selected_algorithms) * len(data_types) * num_trials
        current_test = 0
        
        # Function to generate different data patterns
        def generate_test_data(size, data_type):
            if data_type == "Random":
                return random.sample(range(1, size * 10), size)
            elif data_type == "Nearly Sorted":
                # Create sorted array, then swap 10% of elements
                arr = list(range(1, size + 1))
                num_swaps = max(1, size // 10)
                for _ in range(num_swaps):
                    i, j = random.randint(0, size-1), random.randint(0, size-1)
                    arr[i], arr[j] = arr[j], arr[i]
                return arr
            else:  # Reversed
                return list(range(size, 0, -1))
        
        for data_type in data_types:
            all_results[data_type] = {}
            
            for size in test_sizes:
                all_results[data_type][size] = {}
                
                for algo_name in selected_algorithms:
                    times = []
                    
                    for trial in range(num_trials):
                        current_test += 1
                        status_text.text(f"Testing {algo_name} with {size} elements ({data_type} - Trial {trial+1}/{num_trials})...")
                        progress_bar.progress(current_test / total_tests)
                        
                        # Generate test array based on data type
                        test_array = generate_test_data(size, data_type)
                        
                        # Time the algorithm
                        start_time = time.time()
                        # Run the algorithm (consume generator to actually execute it)
                        list(ALGORITHMS[algo_name](test_array))
                        end_time = time.time()
                        
                        times.append(end_time - start_time)
                    
                    # Store average time
                    all_results[data_type][size][algo_name] = np.mean(times)
        
        progress_bar.empty()
        status_text.empty()
        
        # Display results
        st.success("✅ Performance test complete!")
        
        # Create separate charts for each data type
        for data_type in data_types:
            st.markdown(f"### 📊 Performance on {data_type} Data")
            
            results = all_results[data_type]
            
            # Create comparison chart
            fig = go.Figure()
            
            for algo_name in selected_algorithms:
                times = [results[size][algo_name] for size in test_sizes]
                fig.add_trace(go.Scatter(
                    x=test_sizes,
                    y=times,
                    mode='lines+markers',
                    name=algo_name,
                    line=dict(width=2),
                    marker=dict(size=8)
                ))
            
            fig.update_layout(
                title=f"Execution Time vs Array Size ({data_type} Data)",
                xaxis_title="Array Size (elements)",
                yaxis_title="Time (seconds)",
                hovermode='x unified',
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Results table
            st.markdown(f"#### 📋 Detailed Results for {data_type} Data (seconds)")
            
            import pandas as pd
            df = pd.DataFrame(results).T
            df.index.name = "Array Size"
            st.dataframe(df.style.format("{:.6f}"), use_container_width=True)
        
        # Analysis
        st.markdown("### 🔍 Big O Analysis")

        
        for algo_name in selected_algorithms:
            info = ALGORITHM_INFO[algo_name]
            st.markdown(f"""
            **{algo_name}**
            - Best Case: {info['time_best']}
            - Average Case: {info['time_avg']}
            - Worst Case: {info['time_worst']}
            - Space: {info['space']}
            """)
        
        st.markdown("""
        ### 💡 Observations:
        - **Random Data**: Shows typical average-case performance
        - **Nearly Sorted Data**: Some algorithms (Insertion Sort) perform much better
        - **Reversed Data**: Often worst-case for simple algorithms (Bubble, Selection)
        - **O(n²) algorithms** (Bubble, Insertion, Selection): Time grows quadratically
        - **O(n log n) algorithms** (Merge, Quick): Much faster for large datasets
        - **Quick Sort**: Performance varies with data pattern due to pivot selection
        - **Merge Sort**: Consistent O(n log n) across all data types
        """)



def main():
    """Main application."""
    initialize_session_state()
    
    # Title and description
    st.title("🎯 Sorting Algorithms Visualizer")
    
    # Create tabs for different modes
    tab1, tab2 = st.tabs(["📊 Step-by-Step Visualization", "⚡ Performance Comparison"])
    
    with tab1:
        run_visualization_mode()
    
    with tab2:
        run_performance_mode()


def run_visualization_mode():
    """Step-by-step visualization mode (original functionality)"""
    st.markdown("### Interactive Step-by-Step Visualization")
    
    # Sidebar controls
    with st.sidebar:
        st.header("⚙️ Controls")
        
        # Algorithm selection
        selected_algorithm = st.selectbox(
            "Select Algorithm",
            list(ALGORITHMS.keys()),
            index=list(ALGORITHMS.keys()).index(st.session_state.algorithm)
        )
        
        if selected_algorithm != st.session_state.algorithm:
            st.session_state.algorithm = selected_algorithm
            reset_visualization()
        
        # Display algorithm info
        info = ALGORITHM_INFO[st.session_state.algorithm]
        st.markdown(f"**Description:** {info['description']}")
        st.markdown(f"**Best:** {info['time_best']} | **Average:** {info['time_avg']} | **Worst:** {info['time_worst']}")
        st.markdown(f"**Space Complexity:** {info['space']}")
        
        st.divider()
        
        # Array size
        array_size = st.slider("Array Size", min_value=5, max_value=50, value=20, step=1)
        
        # Data type selection
        data_type = st.selectbox(
            "Data Pattern",
            options=["Random", "Nearly Sorted", "Reversed"],
            index=["Random", "Nearly Sorted", "Reversed"].index(st.session_state.data_type)
        )
        
        if data_type != st.session_state.data_type:
            st.session_state.data_type = data_type
            st.session_state.array = generate_array(array_size, data_type)
            reset_visualization()
        
        # Data type descriptions
        if data_type == "Random":
            st.caption("🎲 Randomly shuffled elements")
        elif data_type == "Nearly Sorted":
            st.caption("📊 90% sorted, 10% out of place")
        else:
            st.caption("🔄 Completely reversed order")
        
        # Generate new array button
        if st.button("🔄 Generate New Array", use_container_width=True):
            st.session_state.array = generate_array(array_size, data_type)
            reset_visualization()
            st.rerun()
        
        # Initialize array if empty
        if len(st.session_state.array) == 0 or len(st.session_state.array) != array_size:
            st.session_state.array = generate_array(array_size, data_type)
            reset_visualization()
        
        st.divider()
        
        # Playback speed
        speed = st.slider("Animation Speed (steps/sec)", min_value=0.5, max_value=10.0, value=2.0, step=0.5)
    
    # Create placeholder for chart (so it can be updated during Play All)
    chart_placeholder = st.empty()
    
    # Display visualization
    if st.session_state.current_step == -1:
        # Show initial array
        fig = create_bar_chart(st.session_state.array, [], [], set(), 0, 0, 0, 
                              len(st.session_state.steps) if st.session_state.steps else 0)
        chart_placeholder.plotly_chart(fig, use_container_width=True)
    else:
        # Show current step
        if st.session_state.steps:
            arr, comparing, swapped, sorted_idx, comparisons, operations = st.session_state.steps[st.session_state.current_step]
            fig = create_bar_chart(arr, comparing, swapped, sorted_idx, 
                                  comparisons, operations, 
                                  st.session_state.current_step + 1, 
                                  len(st.session_state.steps))
            chart_placeholder.plotly_chart(fig, use_container_width=True)
            
            # Show completion message
            if st.session_state.current_step == len(st.session_state.steps) - 1:
                st.success("🎉 Sorting Complete!")
    
    # Control buttons below the chart (removed divider to move buttons closer)
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.button("⏮️ Reset", use_container_width=True):
            reset_visualization()
            st.rerun()
    
    with col2:
        if st.button("⬅️ Step Back", use_container_width=True):
            generate_steps()
            if st.session_state.current_step > 0:
                st.session_state.current_step -= 1
                # Update chart in place
                arr, comparing, swapped, sorted_idx, comparisons, operations = st.session_state.steps[st.session_state.current_step]
                fig = create_bar_chart(arr, comparing, swapped, sorted_idx, 
                                      comparisons, operations, 
                                      st.session_state.current_step + 1, 
                                      len(st.session_state.steps))
                chart_placeholder.plotly_chart(fig, use_container_width=True)
            elif st.session_state.current_step == 0:
                st.session_state.current_step = -1
                # Show initial array
                fig = create_bar_chart(st.session_state.array, [], [], set(), 0, 0, 0, 
                                      len(st.session_state.steps) if st.session_state.steps else 0)
                chart_placeholder.plotly_chart(fig, use_container_width=True)
    
    with col3:
        if st.button("➡️ Step Forward", use_container_width=True):
            generate_steps()
            if st.session_state.current_step < len(st.session_state.steps) - 1:
                st.session_state.current_step += 1
                # Update chart in place
                arr, comparing, swapped, sorted_idx, comparisons, operations = st.session_state.steps[st.session_state.current_step]
                fig = create_bar_chart(arr, comparing, swapped, sorted_idx, 
                                      comparisons, operations, 
                                      st.session_state.current_step + 1, 
                                      len(st.session_state.steps))
                chart_placeholder.plotly_chart(fig, use_container_width=True)
    
    with col4:
        if st.button("▶️ Play All", use_container_width=True):
            play_all_dialog(speed)
    
    with col5:
        if st.button("⏭️ Go to End", use_container_width=True):
            generate_steps()
            st.session_state.current_step = len(st.session_state.steps) - 1
            st.rerun()
    
    # Footer
    st.divider()
    st.markdown("### 📚 About This Project")
    st.markdown("""
    This interactive web application visualizes various sorting algorithms step-by-step.
    - **Compare** different algorithms
    - **Step through** each operation
    - **Understand** how sorting works visually
    
    Perfect for learning and teaching sorting algorithms! 🎓
    """)


if __name__ == "__main__":
    main()
