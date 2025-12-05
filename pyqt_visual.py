"""
PySide6-based Sorting Algorithm Visualizer

A visual demonstration tool for comparing sorting algorithms with:
- Step-by-step visualization with forward/backward navigation
- Performance comparison across different data sizes
- Color-coded bars showing comparison, swap, and sorted states

Usage: python pyqt_visual.py
"""
import sys
import random
import time

try:
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout,
        QPushButton, QLabel, QComboBox, QSizePolicy,
        QSlider, QSpinBox, QFrame, QTabWidget,
        QTableWidget, QTableWidgetItem, QHeaderView,
        QCheckBox, QGroupBox, QProgressBar, QTextEdit,
    )
    from PySide6.QtCore import QTimer, Qt, QThread, Signal
    from PySide6.QtGui import QPainter, QColor, QFont, QPalette
    PYSIDE_AVAILABLE = True
except ImportError:
    PYSIDE_AVAILABLE = False

from algorithms import (
    bubble_sort, quick_sort, merge_sort, 
    insertion_sort, selection_sort
)


# ============= ALGORITHM CONFIGURATION =============

ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Quick Sort": quick_sort,
    "Merge Sort": merge_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
}

ALGORITHM_INFO = {
    "Bubble Sort": {
        "time_best": "O(n)",
        "time_avg": "O(n²)",
        "time_worst": "O(n²)",
        "space": "O(1)",
        "description": "Repeatedly steps through the list, compares adjacent "
                      "elements and swaps them if they are in the wrong order."
    },
    "Quick Sort": {
        "time_best": "O(n log n)",
        "time_avg": "O(n log n)",
        "time_worst": "O(n²)",
        "space": "O(log n)",
        "description": "Divides array into smaller sub-arrays based on a pivot "
                      "element, then recursively sorts the sub-arrays."
    },
    "Merge Sort": {
        "time_best": "O(n log n)",
        "time_avg": "O(n log n)",
        "time_worst": "O(n log n)",
        "space": "O(n)",
        "description": "Divides array into halves, recursively sorts them, "
                      "then merges the sorted halves."
    },
    "Insertion Sort": {
        "time_best": "O(n)",
        "time_avg": "O(n²)",
        "time_worst": "O(n²)",
        "space": "O(1)",
        "description": "Builds the sorted array one item at a time by inserting "
                      "each element into its correct position."
    },
    "Selection Sort": {
        "time_best": "O(n²)",
        "time_avg": "O(n²)",
        "time_worst": "O(n²)",
        "space": "O(1)",
        "description": "Finds the minimum element and swaps it with the first "
                      "unsorted element."
    }
}


# ============= HELPER FUNCTIONS =============

def generate_array(size, data_type="Random", min_val=1, max_val=100):
    """Generate an array for sorting visualization.

    Args:
        size: Number of elements in the array
        data_type: Type of data - "Random", "Nearly Sorted", or "Reversed"
        min_val: Minimum value for array elements
        max_val: Maximum value for array elements (not used currently)
        
    Returns:
        List of integers to be sorted
    """
    if data_type == "Random":
        return random.sample(range(min_val, min_val + size * 5), size)
    
    elif data_type == "Nearly Sorted":
        arr = list(range(min_val, min_val + size))
        num_swaps = max(1, size // 10)
        for _ in range(num_swaps):
            i = random.randint(0, size - 1)
            j = random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    
    else:  # Reversed
        return list(range(min_val + size - 1, min_val - 1, -1))


def measure_algorithm_performance(algorithm, arr):
    """Measure execution time and operation counts for a sorting algorithm.
    
    Args:
        algorithm: Sorting algorithm generator function
        arr: Array to sort
        
    Returns:
        tuple: (elapsed_time_seconds, total_comparisons, total_swaps)
    """
    start_time = time.time()
    gen = algorithm(arr.copy())
    comparisons, swaps = 0, 0
    
    try:
        for state in gen:
            _, _, _, _, comparisons, swaps = state
    except Exception as e:
        print(f"Error measuring algorithm performance: {e}")
        return 0, 0, 0
    
    elapsed_time = time.time() - start_time
    return elapsed_time, comparisons, swaps


# ============= GUI CLASSES =============

if PYSIDE_AVAILABLE:
    
    class PerformanceWorker(QThread):
        """Background thread for running performance tests.
        
        Prevents UI freezing during long-running performance comparisons.
        """
        # Signals
        progress = Signal(int)  # Progress percentage (0-100)
        result = Signal(str, int, float, int, int)  # algo_name, size, time, comps, swaps
        finished = Signal()  # All tests complete
        
        def __init__(self, algorithms, sizes, data_type):
            """Initialize the worker thread.
            
            Args:
                algorithms: Dict of algorithm names to functions
                sizes: List of array sizes to test
                data_type: Type of test data (Random, Nearly Sorted, Reversed)
            """
            super().__init__()
            self.algorithms = algorithms
            self.sizes = sizes
            self.data_type = data_type
            
        def run(self):
            """Execute performance tests for all algorithm/size combinations."""
            total_tests = len(self.algorithms) * len(self.sizes)
            completed = 0
            
            for size in self.sizes:
                # Generate same array once per size for fair comparison
                test_array = generate_array(size, self.data_type)
                
                for algo_name, algo_func in self.algorithms.items():
                    # Measure performance
                    elapsed_time, comparisons, swaps = \
                        measure_algorithm_performance(algo_func, test_array)
                    
                    # Emit result
                    self.result.emit(
                        algo_name, size, elapsed_time, comparisons, swaps
                    )
                    
                    # Update progress
                    completed += 1
                    progress_percent = int((completed / total_tests) * 100)
                    self.progress.emit(progress_percent)
                    
            self.finished.emit()



    class PerformanceComparisonWidget(QWidget):
        """Widget for comparing algorithm performance across different data sizes"""
        
        def __init__(self):
            super().__init__()
            self.results = {}  # {algo_name: {size: (time, comparisons, swaps)}}
            self.init_ui()
            
        def init_ui(self):
            layout = QVBoxLayout()
            layout.setContentsMargins(15, 15, 15, 15)
            layout.setSpacing(15)
            
            # Title
            title = QLabel('Performance Comparison')
            title.setStyleSheet('font-size: 18px; font-weight: bold; color: #2c3e50;')
            layout.addWidget(title)
            
            # Configuration section
            config_group = QGroupBox('Test Configuration')
            config_layout = QVBoxLayout()
            
            # Algorithm selection
            algo_layout = QHBoxLayout()
            algo_layout.addWidget(QLabel('Select Algorithms:'))
            algo_layout.addStretch()
            config_layout.addLayout(algo_layout)
            
            self.algo_checkboxes = {}
            algo_check_layout = QHBoxLayout()
            for algo_name in ALGORITHMS.keys():
                cb = QCheckBox(algo_name)
                cb.setChecked(True)
                self.algo_checkboxes[algo_name] = cb
                algo_check_layout.addWidget(cb)
            algo_check_layout.addStretch()
            config_layout.addLayout(algo_check_layout)
            
            # Data size configuration
            size_layout = QHBoxLayout()
            size_layout.addWidget(QLabel('Test Sizes:'))
            self.size_start = QSpinBox()
            self.size_start.setRange(10, 1000)
            self.size_start.setValue(50)
            self.size_start.setSuffix(' (start)')
            size_layout.addWidget(self.size_start)
            
            self.size_end = QSpinBox()
            self.size_end.setRange(10, 2000)
            self.size_end.setValue(500)
            self.size_end.setSuffix(' (end)')
            size_layout.addWidget(self.size_end)
            
            self.size_step = QSpinBox()
            self.size_step.setRange(10, 500)
            self.size_step.setValue(50)
            self.size_step.setSuffix(' (step)')
            size_layout.addWidget(self.size_step)
            size_layout.addStretch()
            config_layout.addLayout(size_layout)
            
            # Data type selection
            data_type_layout = QHBoxLayout()
            data_type_layout.addWidget(QLabel('Data Type:'))
            self.data_type_combo = QComboBox()
            self.data_type_combo.addItems(["Random", "Nearly Sorted", "Reversed"])
            data_type_layout.addWidget(self.data_type_combo)
            data_type_layout.addStretch()
            config_layout.addLayout(data_type_layout)
            
            config_group.setLayout(config_layout)
            layout.addWidget(config_group)
            
            # Run button and progress
            control_layout = QHBoxLayout()
            self.run_button = QPushButton('Run Performance Tests')
            self.run_button.setStyleSheet('padding: 8px 16px; font-weight: bold;')
            self.run_button.clicked.connect(self.run_tests)
            control_layout.addWidget(self.run_button)
            
            self.progress_bar = QProgressBar()
            self.progress_bar.setVisible(False)
            control_layout.addWidget(self.progress_bar)
            control_layout.addStretch()
            layout.addLayout(control_layout)
            
            # Results table
            self.results_table = QTableWidget()
            self.results_table.setColumnCount(5)
            self.results_table.setHorizontalHeaderLabels(['Algorithm', 'Size', 'Time (s)', 'Comparisons', 'Swaps'])
            self.results_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
            self.results_table.setAlternatingRowColors(True)
            layout.addWidget(self.results_table)
            
            # Recommendation section
            self.recommendation_text = QTextEdit()
            self.recommendation_text.setReadOnly(True)
            self.recommendation_text.setMaximumHeight(150)
            self.recommendation_text.setPlaceholderText('Run tests to see algorithm recommendations...')
            layout.addWidget(QLabel('Recommendations:'))
            layout.addWidget(self.recommendation_text)
            
            self.setLayout(layout)
            
        def run_tests(self):
            # Get selected algorithms
            selected_algos = {
                name: func for name, func in ALGORITHMS.items()
                if self.algo_checkboxes[name].isChecked()
            }
            
            if not selected_algos:
                self.recommendation_text.setText('⚠️ Please select at least one algorithm.')
                return
            
            # Generate size range
            start = self.size_start.value()
            end = self.size_end.value()
            step = self.size_step.value()
            
            if start >= end:
                self.recommendation_text.setText('⚠️ Start size must be less than end size.')
                return
            
            sizes = list(range(start, end + 1, step))
            data_type = self.data_type_combo.currentText()
            
            # Clear previous results
            self.results.clear()
            self.results_table.setRowCount(0)
            self.recommendation_text.clear()
            
            # Show progress bar
            self.progress_bar.setValue(0)
            self.progress_bar.setVisible(True)
            self.run_button.setEnabled(False)
            
            # Start worker thread
            self.worker = PerformanceWorker(selected_algos, sizes, data_type)
            self.worker.progress.connect(self.update_progress)
            self.worker.result.connect(self.add_result)
            self.worker.finished.connect(self.tests_finished)
            self.worker.start()
            
        def update_progress(self, value):
            self.progress_bar.setValue(value)
            
        def add_result(self, algo_name, size, elapsed_time, comparisons, swaps):
            # Store result
            if algo_name not in self.results:
                self.results[algo_name] = {}
            self.results[algo_name][size] = (elapsed_time, comparisons, swaps)
            
            # Add to table
            row = self.results_table.rowCount()
            self.results_table.insertRow(row)
            
            self.results_table.setItem(row, 0, QTableWidgetItem(algo_name))
            self.results_table.setItem(row, 1, QTableWidgetItem(str(size)))
            self.results_table.setItem(row, 2, QTableWidgetItem(f'{elapsed_time:.6f}'))
            self.results_table.setItem(row, 3, QTableWidgetItem(f'{comparisons:,}'))
            self.results_table.setItem(row, 4, QTableWidgetItem(f'{swaps:,}'))
            
            # Color code by performance (relative to this test)
            if elapsed_time < 0.001:
                color = QColor(46, 204, 113, 50)  # Green
            elif elapsed_time < 0.01:
                color = QColor(241, 196, 15, 50)  # Yellow
            else:
                color = QColor(231, 76, 60, 50)  # Red
                
            for col in range(5):
                self.results_table.item(row, col).setBackground(color)
                
        def tests_finished(self):
            self.progress_bar.setVisible(False)
            self.run_button.setEnabled(True)
            self.generate_recommendations()
            
        def generate_recommendations(self):
            if not self.results:
                return
            
            # Analyze results
            avg_times = {}
            avg_comparisons = {}
            total_swaps = {}
            
            for algo_name, size_results in self.results.items():
                times = [r[0] for r in size_results.values()]
                comps = [r[1] for r in size_results.values()]
                swaps_list = [r[2] for r in size_results.values()]
                
                avg_times[algo_name] = sum(times) / len(times)
                avg_comparisons[algo_name] = sum(comps) / len(comps)
                total_swaps[algo_name] = sum(swaps_list)
            
            # Find best performers
            fastest = min(avg_times.keys(), key=lambda k: avg_times[k])
            fewest_comparisons = min(avg_comparisons.keys(), key=lambda k: avg_comparisons[k])
            fewest_swaps = min(total_swaps.keys(), key=lambda k: total_swaps[k])
            
            # Generate recommendation text
            recommendation = "<h3 style='color: #2c3e50;'>Performance Analysis</h3>"
            recommendation += "<div style='margin: 10px 0;'>"
            
            recommendation += f"<p><b style='color: #27ae60;'>⚡ Fastest Algorithm:</b> <b>{fastest}</b> "
            recommendation += f"(avg: {avg_times[fastest]:.6f}s)</p>"
            
            recommendation += f"<p><b style='color: #3498db;'>🔍 Fewest Comparisons:</b> <b>{fewest_comparisons}</b> "
            recommendation += f"(avg: {avg_comparisons[fewest_comparisons]:,.0f})</p>"
            
            recommendation += f"<p><b style='color: #9b59b6;'>↔️ Fewest Swaps:</b> <b>{fewest_swaps}</b> "
            recommendation += f"(total: {total_swaps[fewest_swaps]:,})</p>"
            
            recommendation += "</div><hr><h4 style='color: #2c3e50;'>Recommendations:</h4><ul>"
            
            # Context-based recommendations
            if fastest in ["Quick Sort", "Merge Sort"]:
                recommendation += f"<li><b>{fastest}</b> is excellent for large datasets with O(n log n) time complexity.</li>"
            
            if "Merge Sort" in self.results:
                recommendation += "<li><b>Merge Sort</b> guarantees O(n log n) worst-case but uses O(n) extra space.</li>"
            
            if "Quick Sort" in self.results:
                recommendation += "<li><b>Quick Sort</b> is typically fastest in practice but has O(n²) worst case.</li>"
            
            if "Insertion Sort" in self.results:
                recommendation += "<li><b>Insertion Sort</b> is best for small or nearly sorted datasets.</li>"
            
            if "Bubble Sort" in self.results or "Selection Sort" in self.results:
                recommendation += "<li><b>Bubble/Selection Sort</b> are simple but inefficient for large datasets (O(n²)).</li>"
            
            recommendation += "</ul>"
            
            # Overall recommendation
            recommendation += "<hr><div style='background: #ecf0f1; padding: 10px; border-radius: 5px;'>"
            recommendation += f"<b>💡 Best Overall Choice:</b> <b style='color: #e74c3c;'>{fastest}</b> "
            recommendation += "for general-purpose sorting with the best time-space tradeoff in these tests."
            recommendation += "</div>"
            
            self.recommendation_text.setHtml(recommendation)


    class SortCanvas(QWidget):
        """Custom widget for rendering sorting algorithm visualization.
        
        Displays bars representing array elements with color coding for:
        - Blue: Unsorted elements
        - Orange: Elements being compared
        - Red: Elements being swapped
        - Green: Elements in final sorted position
        """
        
        # Color scheme
        COLOR_UNSORTED = QColor('#3498db')
        COLOR_COMPARING = QColor('#f39c12')
        COLOR_SWAPPING = QColor('#e74c3c')
        COLOR_SORTED = QColor('#2ecc71')
        
        def __init__(self, array=None):
            """Initialize the canvas.
            
            Args:
                array: Initial array to display (optional)
            """
            super().__init__()
            self.array = array or []
            self.comparing = ()
            self.swapped = ()
            self.sorted_idx = set()
            self.comparisons = 0
            self.swaps = 0
            
            # Configure size policies
            self.setMinimumSize(600, 350)
            self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        def update_state(self, array, comparing, swapped, sorted_idx, 
                        comparisons, swaps):
            """Update canvas state and trigger repaint.
            
            Args:
                array: Current array state
                comparing: Indices being compared
                swapped: Indices being swapped
                sorted_idx: Indices in final position
                comparisons: Total comparison count
                swaps: Total swap count
            """
            self.array = array
            self.comparing = tuple(comparing) if comparing else ()
            self.swapped = tuple(swapped) if swapped else ()
            self.sorted_idx = set(sorted_idx) if sorted_idx else set()
            self.comparisons = comparisons
            self.swaps = swaps
            self.update()

        def paintEvent(self, event):
            """Render the array as vertical bars."""
            if not self.array:
                return
                
            qp = QPainter(self)
            self._draw_bars(qp)
            self._draw_indices(qp)
            qp.end()
        
        def _draw_bars(self, qp):
            """Draw bars representing array elements with values on top."""
            w, h = self.width(), self.height()
            n = len(self.array)
            
            if n == 0:
                return
            
            # Calculate dimensions
            bar_width = w / n
            max_value = max(self.array) if self.array else 1
            bottom_margin = 25  # Space for index labels
            top_margin = 25     # Space for value labels
            available_height = h - bottom_margin - top_margin
            
            # Draw each bar
            for i, value in enumerate(self.array):
                # Calculate bar position and size
                x = int(i * bar_width)
                bar_height = int((value / max_value) * max(1, available_height))
                y = top_margin + (available_height - bar_height)
                
                # Choose color based on element state
                color = self._get_bar_color(i)
                
                # Draw bar
                qp.fillRect(x + 1, y, int(bar_width) - 2, bar_height, color)
                
                # Draw value label above bar
                self._draw_value_label(qp, value, x, y, bar_width)
        
        def _get_bar_color(self, index):
            """Determine bar color based on element state."""
            if index in self.swapped:
                return self.COLOR_SWAPPING
            elif index in self.comparing:
                return self.COLOR_COMPARING
            elif index in self.sorted_idx:
                return self.COLOR_SORTED
            else:
                return self.COLOR_UNSORTED
        
        def _draw_value_label(self, qp, value, x, y, bar_width):
            """Draw value label above a bar."""
            font_size = max(8, min(14, int(bar_width / 3)))
            qp.setFont(QFont('Arial', font_size))
            
            value_text = str(value)
            text_width = qp.fontMetrics().boundingRect(value_text).width()
            text_x = x + int(bar_width / 2) - int(text_width / 2)
            text_y = y - 4
            
            qp.setPen(QColor('#000000'))
            qp.drawText(text_x, text_y, value_text)
        
        def _draw_indices(self, qp):
            """Draw index labels below bars."""
            w, h = self.width(), self.height()
            n = len(self.array)
            
            if n == 0:
                return
            
            bar_width = w / n
            bottom_margin = 22
            top_margin = 22
            available_height = h - bottom_margin - top_margin
            
            # Set up font and color
            font_size = max(7, int(bar_width / 4))
            qp.setFont(QFont('Arial', font_size))
            
            try:
                idx_color = self.palette().color(QPalette.WindowText)
            except Exception:
                idx_color = QColor('#000000')
            
            qp.setPen(idx_color)
            
            # Draw index for each element
            for i in range(n):
                idx_text = str(i)
                text_width = qp.fontMetrics().boundingRect(idx_text).width()
                text_height = qp.fontMetrics().height()
                
                text_x = int(i * bar_width) + int(bar_width / 2) - int(text_width / 2)
                text_y = (top_margin + available_height + 
                         int((bottom_margin + text_height) / 2) - text_height // 4)
                
                qp.drawText(text_x, text_y, idx_text)


    class MainWindow(QWidget):
        """
        Main application window with tabbed interface for sorting visualization.
        
        This window contains two tabs:
        1. Visualization Tab: Step-by-step sorting algorithm visualization
        2. Performance Comparison Tab: Batch testing and algorithm recommendations
        
        The visualization tab features:
        - Interactive controls for play/pause, step forward/backward
        - Algorithm selection and array configuration
        - Real-time statistics (comparisons, swaps, steps)
        - Color-coded bar chart with legend
        - Responsive layout that adapts to window size
        """
        
        def __init__(self):
            super().__init__()
            self.setWindowTitle('Sorting Visualizer')

            # Create main layout
            main_layout = QVBoxLayout()
            main_layout.setContentsMargins(0, 0, 0, 0)
            main_layout.setSpacing(0)
            
            # Create tab widget
            self.tab_widget = QTabWidget()
            self.tab_widget.setDocumentMode(True)
            
            # Create visualization tab
            self.visualization_tab = self.create_visualization_tab()
            self.tab_widget.addTab(self.visualization_tab, "🎬 Visualization")
            
            # Create performance comparison tab
            self.performance_tab = PerformanceComparisonWidget()
            self.tab_widget.addTab(self.performance_tab, "📊 Performance Comparison")
            
            main_layout.addWidget(self.tab_widget)
            self.setLayout(main_layout)
            
            # ============= INITIALIZE STATE =============
            self.timer = QTimer(self)
            self.timer.timeout.connect(self.step_forward)

            self.generator = None
            self.is_playing = False
            self.current_algorithm = ALGORITHMS['Bubble Sort']
            self.array = []
            self.finished = True
            self.step_count = 0
            self.step_history = []  # Store history of states for backward navigation
            self.current_step_index = -1  # Track position in history

            # ============= CONNECT SIGNALS =============
            self.play_button.clicked.connect(self.toggle_play)
            self.step_forward_button.clicked.connect(self.step_forward)
            self.step_backward_button.clicked.connect(self.step_backward)
            self.reset_button.clicked.connect(self.reset)
            self.generate_button.clicked.connect(self.generate)
            self.algo_combo.currentTextChanged.connect(self.algo_changed)
            self.size_spin.valueChanged.connect(self.size_changed)
            self.speed_slider.valueChanged.connect(self.speed_changed)
            self.data_combo.currentTextChanged.connect(self.generate)

            # ============= INITIALIZE WINDOW SIZE =============
            try:
                screen = QApplication.primaryScreen()
                if screen is not None:
                    rect = screen.availableGeometry()
                    # Set window to reasonable proportion of screen
                    win_w = int(rect.width() * 0.75)
                    win_h = int(rect.height() * 0.80)
                    self.resize(win_w, win_h)
                    # Center window
                    self.move(rect.x() + (rect.width() - win_w) // 2,
                              rect.y() + (rect.height() - win_h) // 2)
                else:
                    self.resize(1200, 700)
            except Exception:
                self.resize(1200, 700)

            # ============= INITIALIZE DATA =============
            self.generate()
            self.algo_changed(self.algo_combo.currentText())
            
        def resizeEvent(self, event):
            """Handle window resize to adjust font sizes"""
            super().resizeEvent(event)
            # Adjust font sizes based on window height
            window_height = self.height()
            
            # Scale fonts based on window size
            if window_height > 900:
                base_font_size = 13
                desc_font_size = 14
            elif window_height > 700:
                base_font_size = 12
                desc_font_size = 13
            else:
                base_font_size = 11
                desc_font_size = 12
            
            # Update sidebar label fonts
            try:
                self.algo_label_widget.setStyleSheet(f'color: #666; font-size: {base_font_size}px; font-weight: bold;')
                self.desc_label_widget.setStyleSheet(f'color: #2c3e50; font-size: {base_font_size + 1}px; font-weight: bold; margin-top: 10px; margin-bottom: 2px;')
                self.size_label_widget.setStyleSheet(f'color: #666; font-size: {base_font_size}px; font-weight: bold;')
                self.info_desc.setStyleSheet(f"color: #2c3e50; font-size: {desc_font_size}px; margin: 4px 0px;")
                self.info_time.setStyleSheet(f"color: #555; font-size: {base_font_size}px;")
                self.info_space.setStyleSheet(f"color: #555; font-size: {base_font_size}px;")
            except AttributeError:
                pass  # Widgets not created yet
            
        def create_visualization_tab(self):
            """Create the step-by-step visualization tab"""
            tab = QWidget()
            
            # ============= CREATE WIDGETS =============
            self.canvas = SortCanvas([])
            self.canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            
            # Status labels (for top control bar)
            self.comparisons_label = QLabel('Comparisons: 0')
            self.swaps_label = QLabel('Swaps: 0')
            self.step_label = QLabel('Steps: 0')
            
            # Control buttons
            self.play_button = QPushButton('Play')
            self.step_forward_button = QPushButton('Step Forward ▶')
            self.step_backward_button = QPushButton('◀ Step Backward')
            self.reset_button = QPushButton('Reset')
            
            # Algorithm selection
            self.algo_combo = QComboBox()
            for name in ALGORITHMS.keys():
                self.algo_combo.addItem(name)
            self.algo_combo.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            self.algo_combo.setMinimumHeight(28)
            
            # Size controls
            self.size_spin = QSpinBox()
            self.size_spin.setRange(2, 200)
            self.size_spin.setValue(20)
            self.size_spin.setMinimumWidth(60)
            
            # Data type selection
            self.data_combo = QComboBox()
            self.data_combo.addItems(["Random", "Nearly Sorted", "Reversed"])
            self.data_combo.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            
            # Generate button
            self.generate_button = QPushButton('Generate')
            
            # Speed slider
            self.speed_slider = QSlider(Qt.Horizontal)
            self.speed_slider.setRange(10, 1000)
            self.speed_slider.setValue(200)
            self.speed_slider.setMinimumWidth(150)
            
            # Algorithm info labels
            self.info_desc = QLabel('')
            self.info_desc.setWordWrap(True)
            self.info_desc.setStyleSheet("color: #2c3e50; font-size: 12px; margin: 4px 0px;")
            self.info_desc.setMinimumHeight(40)  # Ensure it's visible
            
            self.info_time = QLabel('')
            self.info_time.setWordWrap(True)
            self.info_time.setStyleSheet("color: #555; font-size: 11px;")
            
            self.info_space = QLabel('')
            self.info_space.setStyleSheet("color: #555; font-size: 11px;")

            # ============= BUILD SIDEBAR LAYOUT =============
            sidebar_layout = QVBoxLayout()
            sidebar_layout.setSpacing(12)
            sidebar_layout.setContentsMargins(12, 12, 12, 12)
            
            # Algorithm selection section
            algo_label = QLabel('Select Algorithm')
            algo_label.setStyleSheet('color: #666; font-size: 12px; font-weight: bold;')
            self.algo_label_widget = algo_label  # Store for resize
            sidebar_layout.addWidget(algo_label)
            sidebar_layout.addWidget(self.algo_combo)
            
            # Description section
            desc_label = QLabel('Description:')
            desc_label.setStyleSheet('color: #666; font-size: 12px; font-weight: bold; margin-top: 10px; margin-bottom: 2px;')
            self.desc_label_widget = desc_label  # Store for resize
            sidebar_layout.addWidget(desc_label)
            sidebar_layout.addWidget(self.info_desc)
            
            # Complexity section
            sidebar_layout.addWidget(self.info_time)
            sidebar_layout.addWidget(self.info_space)
            
            # Separator line
            separator = QFrame()
            separator.setFrameShape(QFrame.HLine)
            separator.setFrameShadow(QFrame.Sunken)
            separator.setStyleSheet("margin: 8px 0px;")
            sidebar_layout.addWidget(separator)
            
            # Size controls section
            size_label = QLabel('Array Configuration')
            size_label.setStyleSheet('color: #666; font-size: 11px; font-weight: bold;')
            self.size_label_widget = size_label  # Store for resize
            sidebar_layout.addWidget(size_label)
            
            # Size input row
            size_row = QHBoxLayout()
            size_row.setSpacing(6)
            size_row.addWidget(QLabel('Size:'))
            size_row.addWidget(self.size_spin)
            size_row.addStretch()
            sidebar_layout.addLayout(size_row)
            
            # Type input row
            type_row = QHBoxLayout()
            type_row.setSpacing(6)
            type_row.addWidget(QLabel('Type:'))
            type_row.addWidget(self.data_combo)
            sidebar_layout.addLayout(type_row)
            
            # Generate button
            sidebar_layout.addWidget(self.generate_button)
            
            # Push everything to top
            sidebar_layout.addStretch()
            
            # Sidebar frame
            sidebar_frame = QFrame()
            sidebar_frame.setFrameShape(QFrame.StyledPanel)
            sidebar_frame.setLayout(sidebar_layout)
            sidebar_frame.setMinimumWidth(250)
            sidebar_frame.setMaximumWidth(350)  # Increased max width for fullscreen
            sidebar_frame.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)
            
            # ============= BUILD TOP CONTROL BAR =============
            control_bar = QHBoxLayout()
            control_bar.setSpacing(10)
            control_bar.setContentsMargins(10, 8, 10, 8)
            
            # Playback controls
            control_bar.addWidget(self.play_button)
            control_bar.addWidget(self.step_backward_button)
            control_bar.addWidget(self.step_forward_button)
            control_bar.addWidget(self.reset_button)
            
            # Spacing between controls and speed
            control_bar.addSpacing(20)
            
            # Speed control
            speed_label = QLabel('Speed')
            control_bar.addWidget(speed_label)
            control_bar.addWidget(self.speed_slider)
            
            # Push stats to the right
            control_bar.addStretch()
            
            # Status labels
            control_bar.addWidget(self.comparisons_label)
            control_bar.addSpacing(15)
            control_bar.addWidget(self.swaps_label)
            control_bar.addSpacing(15)
            control_bar.addWidget(self.step_label)
            
            # ============= BUILD CANVAS AREA =============
            canvas_layout = QVBoxLayout()
            canvas_layout.setContentsMargins(20, 20, 20, 10)
            
            # Add canvas - it will expand with available space
            canvas_layout.addWidget(self.canvas, 1)  # stretch factor 1
            
            # Add color legend below canvas
            legend_layout = QHBoxLayout()
            legend_layout.setSpacing(20)
            legend_layout.setContentsMargins(10, 10, 10, 10)
            
            # Center the legend
            legend_layout.addStretch()
            
            # Blue - Unsorted
            blue_icon = QLabel()
            blue_icon.setFixedSize(20, 20)
            blue_icon.setStyleSheet("background-color: #3498db; border: 1px solid #2980b9; border-radius: 3px;")
            blue_label = QLabel("Blue: Unsorted")
            blue_label.setStyleSheet("color: #2c3e50; font-size: 12px;")
            legend_layout.addWidget(blue_icon)
            legend_layout.addWidget(blue_label)
            
            # Orange - Comparing
            orange_icon = QLabel()
            orange_icon.setFixedSize(20, 20)
            orange_icon.setStyleSheet("background-color: #f39c12; border: 1px solid #e67e22; border-radius: 3px;")
            orange_label = QLabel("Orange: Comparing")
            orange_label.setStyleSheet("color: #2c3e50; font-size: 12px;")
            legend_layout.addWidget(orange_icon)
            legend_layout.addWidget(orange_label)
            
            # Red - Swapping
            red_icon = QLabel()
            red_icon.setFixedSize(20, 20)
            red_icon.setStyleSheet("background-color: #e74c3c; border: 1px solid #c0392b; border-radius: 3px;")
            red_label = QLabel("Red: Swapping")
            red_label.setStyleSheet("color: #2c3e50; font-size: 12px;")
            legend_layout.addWidget(red_icon)
            legend_layout.addWidget(red_label)
            
            # Green - Sorted
            green_icon = QLabel()
            green_icon.setFixedSize(20, 20)
            green_icon.setStyleSheet("background-color: #2ecc71; border: 1px solid #27ae60; border-radius: 3px;")
            green_label = QLabel("Green: Sorted")
            green_label.setStyleSheet("color: #2c3e50; font-size: 12px;")
            legend_layout.addWidget(green_icon)
            legend_layout.addWidget(green_label)
            
            legend_layout.addStretch()
            
            canvas_layout.addLayout(legend_layout)
            
            # ============= BUILD MAIN CONTENT AREA =============
            main_content_layout = QVBoxLayout()
            main_content_layout.setSpacing(0)
            main_content_layout.setContentsMargins(0, 0, 0, 0)
            
            # Add control bar at top
            main_content_layout.addLayout(control_bar)
            
            # Add separator line
            control_separator = QFrame()
            control_separator.setFrameShape(QFrame.HLine)
            control_separator.setFrameShadow(QFrame.Sunken)
            main_content_layout.addWidget(control_separator)
            
            # Add canvas area
            main_content_layout.addLayout(canvas_layout)
            
            # Main content widget
            main_content_widget = QWidget()
            main_content_widget.setLayout(main_content_layout)
            main_content_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            
            # ============= BUILD TAB LAYOUT =============
            tab_layout = QHBoxLayout()
            tab_layout.setSpacing(0)
            tab_layout.setContentsMargins(0, 0, 0, 0)
            
            # Add sidebar and main content
            tab_layout.addWidget(sidebar_frame)
            tab_layout.addWidget(main_content_widget, 1)  # stretch factor 1 for main content
            
            tab.setLayout(tab_layout)
            return tab
        
        # ============= EVENT HANDLERS =============
        
        def size_changed(self, size):
            """Handle array size changes - regenerates array with new size."""
            self.generate()

        def algo_changed(self, name):
            """Handle algorithm selection changes - updates info panel and resets visualization."""
            self.current_algorithm = ALGORITHMS.get(name, bubble_sort)
            info = ALGORITHM_INFO.get(name, {})
            self.info_desc.setText(info.get('description', ''))
            self.info_time.setText(f"Best: {info.get('time_best', '')}   Avg: {info.get('time_avg', '')}   Worst: {info.get('time_worst', '')}")
            self.info_space.setText(f"Space: {info.get('space', '')}")
            self.reset()

        def speed_changed(self, val):
            """Handle speed slider changes - updates timer interval if animation is playing."""
            if self.timer.isActive():
                self.timer.setInterval(val)

        def generate(self):
            """Generate a new array based on current size and data type settings."""
            size = self.size_spin.value()
            data_type = self.data_combo.currentText()
            self.array = generate_array(size, data_type)
            self.canvas.update_state(self.array, (), (), (), 0, 0)
            self.reset()

        # ============= PLAYBACK CONTROLS =============
        
        def toggle_play(self):
            """Toggle between play and pause states for animation."""
            if not self.generator or self.finished:
                self.start_generator()
            if not self.timer.isActive():
                self.timer.start(self.speed_slider.value())
                self.play_button.setText('Pause')
            else:
                self.timer.stop()
                self.play_button.setText('Play')

        def start_generator(self):
            """Initialize a new sorting generator and reset step history."""
            self.generator = self.current_algorithm(self.array.copy())
            self.finished = False
            self.step_history.clear()
            self.current_step_index = -1
            # Get and store the initial state from the generator
            # (all algorithms yield initial state as first step)
            try:
                initial_state = next(self.generator)
                self.step_history.append(initial_state)
                self.current_step_index = 0
            except StopIteration:
                # Handle edge case of empty generator
                initial_state = (self.array.copy(), (), (), (), 0, 0)
                self.step_history.append(initial_state)
                self.current_step_index = 0
                self.finished = True

        def step_forward(self):
            """
            Move forward one step in the sorting visualization.
            
            If replaying from history (not at the end), moves forward in history.
            Otherwise, generates a new step from the sorting algorithm.
            """
            # If we're replaying from history (not at the end), just move forward in history
            if self.current_step_index < len(self.step_history) - 1:
                self.current_step_index += 1
                state = self.step_history[self.current_step_index]
                arr, comparing, swapped, sorted_idx, comparisons, swaps = state
                
                self.canvas.update_state(arr, comparing, swapped, sorted_idx, comparisons, swaps)
                self.step_count = self.current_step_index
                self.step_label.setText(f"Step: {self.step_count}")
                self.comparisons_label.setText(f"Comparisons: {comparisons}")
                self.swaps_label.setText(f"Swaps: {swaps}")
                self.update_button_states()
                return
            
            # Otherwise, generate a new step
            if not self.generator or self.finished:
                self.start_generator()
                return
                
            try:
                arr, comparing, swapped, sorted_idx, comparisons, swaps = next(self.generator)
                
                # Store this state in history
                state = (arr.copy(), comparing, swapped, sorted_idx, comparisons, swaps)
                self.step_history.append(state)
                self.current_step_index = len(self.step_history) - 1
                
                self.canvas.update_state(arr, comparing, swapped, sorted_idx, comparisons, swaps)
                # increment the UI step counter and update labels
                self.step_count = self.current_step_index
                self.step_label.setText(f"Step: {self.step_count}")
                self.comparisons_label.setText(f"Comparisons: {comparisons}")
                self.swaps_label.setText(f"Swaps: {swaps}")
                self.update_button_states()
            except StopIteration:
                self.finished = True
                self.timer.stop()
                self.play_button.setText('Play')
                self.update_button_states()
        
        def step_backward(self):
            """
            Move backward one step in the sorting visualization.
            
            Navigates through the stored step history to show previous states.
            Disabled when at the beginning of the history.
            """
            if self.current_step_index > 0:
                self.current_step_index -= 1
                state = self.step_history[self.current_step_index]
                arr, comparing, swapped, sorted_idx, comparisons, swaps = state
                self.canvas.update_state(arr, comparing, swapped, sorted_idx, comparisons, swaps)
                self.step_count = self.current_step_index
                self.step_label.setText(f"Step: {self.step_count}")
                self.comparisons_label.setText(f"Comparisons: {comparisons}")
                self.swaps_label.setText(f"Swaps: {swaps}")
                self.update_button_states()
        
        def update_button_states(self):
            """
            Enable/disable step navigation buttons based on current position.
            
            - Backward button: disabled at beginning of history
            - Forward button: disabled when finished and at end of history
            """
            self.step_backward_button.setEnabled(self.current_step_index > 0)
            self.step_forward_button.setEnabled(not (self.finished and self.current_step_index == len(self.step_history) - 1))

        def reset(self):
            """
            Reset the visualization to initial state.
            
            Stops any running animation, clears step history, and displays
            the unsorted array.
            """
            if self.timer.isActive():
                self.timer.stop()
            self.play_button.setText('Play')
            # Create a fresh generator and clear history
            self.generator = self.current_algorithm(self.array.copy())
            self.finished = False
            self.step_history.clear()
            self.current_step_index = -1
            
            # Store initial state
            initial_state = (self.array.copy(), (), (), (), 0, 0)
            self.step_history.append(initial_state)
            self.current_step_index = 0
            
            # reset step counter and labels
            self.step_count = 0
            self.step_label.setText("Step: 0")
            self.comparisons_label.setText("Comparisons: 0")
            self.swaps_label.setText("Swaps: 0")
            # Display the initial unsorted array
            self.canvas.update_state(self.array, (), (), (), 0, 0)
            # Update button states
            self.update_button_states()

        # array table removed - no update_table function required


def main():
    if not PYSIDE_AVAILABLE:
        print("PySide6 is not installed. Install it with: pip install PySide6")
        return
    app = QApplication([])
    w = MainWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
