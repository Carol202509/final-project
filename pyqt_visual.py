"""
PySide6-based Sorting Algorithm Visualizer

Usage: python pyqt_visual.py

This is a minimal PySide6 GUI that uses the sorting algorithm
generators in the `algorithms` package. It demonstrates play/step
controls and animation using QTimer.
"""
import sys
import random
from typing import Callable

try:
    from PySide6.QtWidgets import (
        QApplication,
        QWidget,
        QVBoxLayout,
        QHBoxLayout,
        QPushButton,
        QLabel,
        QComboBox,
        QStyle,
    QSizePolicy,
        QSlider,
        QSpinBox,
        QFrame,
    )
    from PySide6.QtCore import QTimer, Qt
    from PySide6.QtGui import QPainter, QColor, QFont, QPalette
    PYSIDE_AVAILABLE = True
except Exception:
    # If PySide6 is not installed, we provide a helpful message and avoid import errors
    PYSIDE_AVAILABLE = False

from algorithms import bubble_sort, quick_sort, merge_sort, insertion_sort, selection_sort


ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Quick Sort": quick_sort,
    "Merge Sort": merge_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
}

# Algorithm descriptions (copied from app.py for reference in the GUI)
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


def generate_array(size, data_type="Random", min_val=1, max_val=100):
    """Generate an array based on the specified data type.

    Args:
        size: number of items
        data_type: "Random", "Nearly Sorted", or "Reversed"
    """
    if data_type == "Random":
        return random.sample(range(min_val, min_val + size * 5), size)
    elif data_type == "Nearly Sorted":
        arr = list(range(min_val, min_val + size))
        num_swaps = max(1, size // 10)
        for _ in range(num_swaps):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    else:
        # Reversed
        return list(range(min_val + size - 1, min_val - 1, -1))


if PYSIDE_AVAILABLE:
    class SortCanvas(QWidget):
        def __init__(self, array=None):
            super().__init__()
            self.array = array or []
            self.comparing = ()
            self.swapped = ()
            self.sorted_idx = set()
            # Smaller sensible minimum so it can expand/shrink with the window
            self.setMinimumSize(400, 300)

        def update_state(self, array, comparing, swapped, sorted_idx, comparisons, swaps):
            # Update the canvas state and request a repaint
            self.array = array
            self.comparing = tuple(comparing) if comparing else ()
            self.swapped = tuple(swapped) if swapped else ()
            self.sorted_idx = set(sorted_idx) if sorted_idx else set()
            # keep counters for overlay/drawing
            self.comparisons = comparisons
            self.swaps = swaps
            self.update()

        def paintEvent(self, event):
            qp = QPainter(self)
            w = self.width()
            h = self.height()
            n = len(self.array)
            if n == 0:
                qp.end()
                return
            bar_w = w / n
            max_v = max(self.array) if any(self.array) else 1
            # Reserve a bottom margin for index labels (so they appear under the bars)
            bottom_margin = 22
            # Also leave a small top margin for overlay text
            top_margin = 22
            available_height = h - bottom_margin - top_margin
            for i, val in enumerate(self.array):
                x = int(i * bar_w)
                bar_h = int((val / max_v) * max(1, available_height))
                y = top_margin + (available_height - bar_h)
                if i in self.swapped:
                    color = QColor('#e74c3c')
                elif i in self.comparing:
                    color = QColor('#f39c12')
                elif i in self.sorted_idx:
                    color = QColor('#2ecc71')
                else:
                    color = QColor('#3498db')
                qp.fillRect(x + 1, y, int(bar_w) - 2, bar_h, color)
                # Write the value on top of the bar when possible; otherwise, draw it inside the bar
                # Choose font size based on bar width
                font_size = max(8, min(14, int(bar_w / 3)))
                qp.setFont(QFont('Arial', font_size))
                value_text = str(val)
                text_width = qp.fontMetrics().boundingRect(value_text).width()
                text_height = qp.fontMetrics().height()
                text_x = x + int(bar_w / 2) - int(text_width / 2)
                # Always draw the value above the bar. This may overlap the overlay
                # text when bars are very close to the top, but it matches the
                # requested behavior to remove the inside-bar rendering.
                text_y = y - 4
                qp.setPen(QColor('#000000'))
                qp.drawText(text_x, text_y, value_text)

            # Draw indices under each bar (always under the bars). Using a slightly
            # smaller font and the palette WindowText color for clarity.
            qp.setFont(QFont('Arial', max(7, int(bar_w / 4))))
            # Use the widget palette to select a readable text color for indices
            try:
                pal = self.palette()
                idx_color = pal.color(QPalette.WindowText)
            except Exception:
                idx_color = QColor('#000000')
            qp.setPen(idx_color)
            for i in range(n):
                idx_text = str(i)
                text_width = qp.fontMetrics().boundingRect(idx_text).width()
                text_x = int(i * bar_w) + int(bar_w / 2) - int(text_width / 2)
                # Place index inside the bottom margin under the bars
                idx_font = QFont('Arial', max(7, int(bar_w / 4)))
                qp.setFont(idx_font)
                idx_text_height = qp.fontMetrics().height()
                # Center the index vertically within the bottom margin
                text_y = top_margin + available_height + int((bottom_margin + idx_text_height) / 2) - idx_text_height // 4
                qp.drawText(text_x, text_y, idx_text)

            # Stats are now shown in the control bar, no overlay needed
            qp.end()


    class MainWindow(QWidget):
        def __init__(self):
            super().__init__()
            self.setWindowTitle('Sorting Visualizer')

            # ============= CREATE WIDGETS =============
            self.canvas = SortCanvas([])
            self.canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            
            # Status labels (for top control bar)
            self.comparisons_label = QLabel('Comparisons: 0')
            self.swaps_label = QLabel('Swaps: 0')
            self.step_label = QLabel('Step: 0')
            
            # Control buttons
            self.play_button = QPushButton('Play')
            self.step_button = QPushButton('Total Steps')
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
            self.info_desc.setStyleSheet("color: #555; font-size: 12px; margin: 8px 0px;")
            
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
            algo_label.setStyleSheet('color: #666; font-size: 11px; font-weight: bold;')
            sidebar_layout.addWidget(algo_label)
            sidebar_layout.addWidget(self.algo_combo)
            
            # Description section
            desc_label = QLabel('Description:')
            desc_label.setStyleSheet('color: #333; font-size: 11px; font-weight: bold; margin-top: 8px;')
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
            self.sidebar_frame = QFrame()
            self.sidebar_frame.setFrameShape(QFrame.StyledPanel)
            self.sidebar_frame.setLayout(sidebar_layout)
            self.sidebar_frame.setMinimumWidth(250)
            self.sidebar_frame.setMaximumWidth(300)
            self.sidebar_frame.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)
            
            # ============= BUILD TOP CONTROL BAR =============
            control_bar = QHBoxLayout()
            control_bar.setSpacing(10)
            control_bar.setContentsMargins(10, 8, 10, 8)
            
            # Playback controls
            control_bar.addWidget(self.play_button)
            control_bar.addWidget(self.step_button)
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
            canvas_layout.setContentsMargins(10, 10, 10, 10)
            canvas_layout.addWidget(self.canvas)
            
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
            
            # ============= BUILD MAIN WINDOW LAYOUT =============
            main_layout = QHBoxLayout()
            main_layout.setSpacing(0)
            main_layout.setContentsMargins(0, 0, 0, 0)
            
            # Add sidebar and main content
            main_layout.addWidget(self.sidebar_frame)
            main_layout.addWidget(main_content_widget, 1)  # stretch factor 1 for main content
            
            self.setLayout(main_layout)

            # ============= INITIALIZE STATE =============
            self.timer = QTimer(self)
            self.timer.timeout.connect(self.step)

            self.generator = None
            self.is_playing = False
            self.current_algorithm = ALGORITHMS['Bubble Sort']
            self.array = []
            self.finished = True
            self.step_count = 0

            # ============= CONNECT SIGNALS =============
            self.play_button.clicked.connect(self.toggle_play)
            self.step_button.clicked.connect(self.step)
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

        def size_changed(self, size):
            # regenerate with new size
            self.generate()

        def algo_changed(self, name):
            self.current_algorithm = ALGORITHMS.get(name, bubble_sort)
            info = ALGORITHM_INFO.get(name, {})
            self.info_desc.setText(info.get('description', ''))
            self.info_time.setText(f"Best: {info.get('time_best', '')}   Avg: {info.get('time_avg', '')}   Worst: {info.get('time_worst', '')}")
            self.info_space.setText(f"Space: {info.get('space', '')}")
            self.reset()

        def speed_changed(self, val):
            # Update timer interval based on slider
            if self.timer.isActive():
                self.timer.setInterval(val)

        def generate(self):
            size = self.size_spin.value()
            data_type = self.data_combo.currentText()
            self.array = generate_array(size, data_type)
            self.canvas.update_state(self.array, (), (), (), 0, 0)
            self.reset()

        def toggle_play(self):
            if not self.generator or self.finished:
                self.start_generator()
            if not self.timer.isActive():
                self.timer.start(self.speed_slider.value())
                self.play_button.setText('Pause')
            else:
                self.timer.stop()
                self.play_button.setText('Play')

        def start_generator(self):
            # Create a fresh generator from current algorithm and array copy
            self.generator = self.current_algorithm(self.array.copy())
            self.finished = False

        def step(self):
            if not self.generator or self.finished:
                self.start_generator()
            try:
                arr, comparing, swapped, sorted_idx, comparisons, swaps = next(self.generator)
                self.canvas.update_state(arr, comparing, swapped, sorted_idx, comparisons, swaps)
                # increment the UI step counter and update labels
                self.step_count += 1
                self.step_label.setText(f"Step: {self.step_count}")
                self.comparisons_label.setText(f"Comparisons: {comparisons}")
                self.swaps_label.setText(f"Swaps: {swaps}")
                # Table removed — nothing to update here
            except StopIteration:
                self.finished = True
                self.timer.stop()
                self.play_button.setText('Play')

        def reset(self):
            if self.timer.isActive():
                self.timer.stop()
            self.play_button.setText('Play')
            self.generator = self.current_algorithm(self.array.copy())
            self.finished = False
            # reset step counter and labels
            self.step_count = 0
            self.step_label.setText("Step: 0")
            self.comparisons_label.setText("Comparisons: 0")
            self.swaps_label.setText("Swaps: 0")
            # Draw the initial state (first yield) if available
            try:
                arr, comparing, swapped, sorted_idx, comparisons, swaps = next(self.generator)
                self.canvas.update_state(arr, comparing, swapped, sorted_idx, comparisons, swaps)
                # update labels to reflect initial values if provided
                self.comparisons_label.setText(f"Comparisons: {comparisons}")
                self.swaps_label.setText(f"Swaps: {swaps}")
            except StopIteration:
                # In case the generator yields nothing
                self.canvas.update_state(self.array, (), (), (), 0, 0)
                self.finished = True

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
