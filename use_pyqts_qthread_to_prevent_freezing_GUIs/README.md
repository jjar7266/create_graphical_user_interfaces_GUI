# Use PyQt's QThread to Prevent Freezing GUIs

Practice project and code examples for the Real Python tutorial
*Use PyQt's QThread to Prevent Freezing GUIs*
by Leodanis Pozo Ramos.

## Setup (Windows / PowerShell + uv)

1. Create and activate the virtual environment:

       uv venv
       .venv\Scripts\Activate.ps1

2. Install PyQt6 and type stubs:

       uv pip install PyQt6 PyQt6-stubs

## VS Code / Pylance Troubleshooting

- **Red squiggles on `pyqtSignal()` / `pyqtSignal(int)`:** PyQt6's built-in `.pyi` stubs do not fully describe `pyqtSignal` signatures for Pylance. Installing `PyQt6-stubs` resolves these false-positive type errors across the workspace without needing `# type: ignore`.
- **Red squiggles on `self.centralWidget`:** `QMainWindow` already defines a built-in `.centralWidget()` method. Always name the attribute `self.central_widget` (snake_case) to avoid colliding with the inherited method.
- **Red squiggles on `self.thread`:** `QObject` (inherited by `QMainWindow`) already defines a built-in `.thread()` method. Name the thread attribute `self.worker_thread` to avoid a method-vs-attribute collision.
- **Red squiggles on `QThreadPool.globalInstance()`:** `PyQt6-stubs` types `.globalInstance()` as `QThreadPool | None`. Add `assert pool is not None` immediately after retrieving the pool to narrow the type for Pylance.

## Project Structure

- `freezing_gui.py` - Demonstration of a long-running task blocking the main GUI thread
- `responsive_gui_app.py` - Moving a `QObject` worker to a `QThread` using `moveToThread()`
- `qthread_pool.py` - Reusing worker threads with `QRunnable` and `QThreadPool`
- `qmutex_shared_data.py` - Communicating via signals/slots and protecting shared state with `QMutex`
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Progress

- [x] Freezing a GUI With Long-Running Tasks
- [x] Multithreading: The Basics
- [x] Multithreading in PyQt With QThread
- [x] Using QThread vs Python's threading
- [x] Using QThread to Prevent Freezing GUIs (Worker, Passing Data, Stopping Early)
- [x] Reusing Threads: QRunnable and QThreadPool
- [ ] Communicating With Worker QThreads (Signals/Slots, Sharing Data, QMutex)
- [ ] Multithreading in PyQt: Best Practices
