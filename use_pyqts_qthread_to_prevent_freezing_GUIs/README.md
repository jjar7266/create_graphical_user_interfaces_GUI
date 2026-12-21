# Use PyQt's QThread to Prevent Freezing GUIs

Practice project and code examples for the Real Python tutorial
*Use PyQt's QThread to Prevent Freezing GUIs*
by Leodanis Pozo Ramos.

## Setup (Windows / PowerShell + uv)

1. Create and activate the virtual environment:

       uv venv
       .venv\Scripts\Activate.ps1

2. Install PyQt6:

       uv pip install PyQt6

## Project Structure

- `freezing_gui.py` - Demonstration of a long-running task blocking the main GUI thread
- `qthread_worker.py` - Moving a `QObject` worker to a `QThread` using `moveToThread()`
- `qthread_pool.py` - Reusing worker threads with `QRunnable` and `QThreadPool`
- `qmutex_shared_data.py` - Communicating via signals/slots and protecting shared state with `QMutex`
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Progress

- [ ] Freezing a GUI With Long-Running Tasks
- [ ] Multithreading: The Basics
- [ ] Multithreading in PyQt With QThread
- [ ] Using QThread vs Python's threading
- [ ] Using QThread to Prevent Freezing GUIs (Worker, Passing Data, Stopping Early)
- [ ] Reusing Threads: QRunnable and QThreadPool
- [ ] Communicating With Worker QThreads (Signals/Slots, Sharing Data, QMutex)
- [ ] Multithreading in PyQt: Best Practices
