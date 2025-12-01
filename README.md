# Sorting Algorithms Visualizer - Web Application

A beautiful web-based application for visualizing sorting algorithms step-by-step with interactive controls.

## 🌐 Web-Based Features

- 🎯 **5 Sorting Algorithms**:
  - Bubble Sort
  - Quick Sort
  - Merge Sort
  - Insertion Sort
  - Selection Sort

- 🎮 **Interactive Web Controls**:
  - ▶️ Play All - Watch the complete animation
  - ➡️ Step Forward - Move to next step
  - ⬅️ Step Back - Move to previous step
  - ⏮️ Reset - Start over
  - ⏭️ Go to End - Jump to final result
  - 🎚️ Speed Control - Adjust animation speed (1-20 steps/sec)
  - 📏 Array Size - Change the number of elements (5-50)

- 📊 **Beautiful Visual Feedback**:
  - **Blue bars**: Unsorted elements
  - **Orange bars**: Elements being compared
  - **Red bars**: Elements being swapped/moved
  - **Green bars**: Elements in their final sorted position
  - Real-time statistics: Comparisons, Operations, Current Step
  - Algorithm complexity information

- 🎨 **Modern Web Interface**:
  - Responsive design
  - Interactive Plotly charts
  - Sidebar with controls
  - Color-coded legend
  - Algorithm descriptions and complexity

## Requirements

- Python 3.7 or higher
- streamlit
- plotly
- numpy
 - PySide6  # optional, for desktop demo

## Installation

1. **Clone or download this project**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the web application:
```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

### How to Use:

1. **Select an algorithm** from the sidebar dropdown
2. **Adjust array size** using the slider (5-50 elements)
3. **Click "Generate New Array"** to create a new random array
4. **Control the visualization**:
   - Click **"Step Forward"** to advance one step at a time
   - Click **"Step Back"** to review previous steps
   - Click **"Play All"** to watch the complete animation
   - Click **"Reset"** to start over
   - Click **"Go to End"** to see the final sorted array
5. **Adjust speed** using the speed slider (1-20 steps/second)
6. **View statistics** - Comparisons and operations are displayed on the chart

### Desktop Version (Alternative)

If you prefer a desktop GUI application (PySide6), run the PySide6 demo:
```bash
python pyqt_visual.py
```
Install Qt bindings if not present:
```bash
pip install PySide6
```

## Project Structure

```
sorting-visualizer/
├── app.py                  # Streamlit web application (MAIN)
├── main.py                 # Alternative Tkinter desktop app
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── algorithms/            # Sorting algorithm implementations
│   ├── __init__.py
│   ├── bubble_sort.py
│   ├── quick_sort.py
│   ├── merge_sort.py
│   ├── insertion_sort.py
│   └── selection_sort.py
├── visualization/         # Matplotlib visualization (for desktop)
│   ├── __init__.py
│   └── visualizer.py
└── ui/                    # Tkinter UI controls (for desktop)
    ├── __init__.py
    └── control_panel.py
```

## Algorithm Complexity

| Algorithm | Time (Best) | Time (Average) | Time (Worst) | Space |
|-----------|-------------|----------------|--------------|-------|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) |

## Customization

- **Change color scheme**: Edit colors in `visualization/visualizer.py`
- **Add new algorithms**: Create a new file in `algorithms/` following the generator pattern
- **Modify UI**: Update `ui/control_panel.py` for different controls

## For Your Final Project

### Presentation Tips:
1. Demonstrate the **step-by-step** control feature
2. Compare **different algorithms** on the same dataset
3. Show **best/worst case** scenarios for each algorithm
4. Explain the **color coding** system
5. Discuss **time complexity** visible in the comparison counters

### Potential Extensions:
- Save visualization as GIF/video
- Compare two algorithms side-by-side
- Add more algorithms (Heap Sort, Radix Sort, etc.)
- Custom input arrays
- Sound effects for comparisons/swaps
- Algorithm explanation panel

## License

Free to use for educational purposes.

## Author

Created for final project - Sorting Algorithms Visualization

---

**Enjoy learning about sorting algorithms! 🎓**
