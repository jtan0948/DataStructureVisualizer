Project Title:
Data Structure Visualizer

Project Description:
This project is a Python-based visual data structure learning program. It uses a graphical user interface to help users understand how common data structures and algorithms work through simple visual demonstrations.

Main Script:
Please run the following file to start the program:

    python main.py

If the above command does not work, please try:

    python3 main.py

Required External Library:
This project uses pygame-ce / pygame for GUI rendering.

To install the required library, please run:

    pip install pygame-ce

Project Features:
This project includes visual demonstrations of the following data structures and algorithms:

1. Linked List
   - Shows how nodes are connected using arrows.
   - Demonstrates basic linked list structure and operations.

2. Stack
   - Demonstrates the Last In, First Out (LIFO) principle.
   - Shows stack push and pop operations visually.

3. Queue
   - Demonstrates the First In, First Out (FIFO) principle.
   - Shows enqueue and dequeue operations visually.

4. Binary Tree
   - Shows the structure of a binary tree.
   - Includes visual tree nodes and parent-child relationships.

5. Graph
   - Shows graph nodes and edges.
   - Helps demonstrate how graph structures are connected.

6. Sorting Algorithms
   - Includes visual demonstrations of sorting methods.
   - Users can observe how elements are compared and rearranged step by step.

7. Binary Search
   - Demonstrates the binary search process.
   - Shows left, middle, and right pointers during the search process.

Folder Structure:
The project uses multiple Python files organized into folders:

main.py
app.py
settings.py

pages/
    Contains the GUI pages for each data structure or algorithm.

structures/
    Contains the logic classes for each data structure or algorithm.

ui/
    Contains reusable user interface components, such as buttons.

Important Notes:
This is a GUI-based application. It opens a Pygame window when running.

Because this project uses pygame-ce / pygame for graphical rendering, it may not run correctly in Ed's online terminal environment, since Ed may not support GUI display.

Please run this project on a local computer with a graphical desktop environment.

This project does not use:
- Audio processing
- Video processing
- Web-based applications
- Networking-based applications

This project does use:
- An external library: pygame-ce / pygame
- GUI rendering

- ## Built With

Course: **COMP9001 — Introduction to Programming** (University of Sydney)

Advanced topics demonstrated:

- More Flow Control – used `break`, `continue`, and `return` to manage program flow, stop loops, skip unnecessary checks, and exit functions early when needed (Week 8).
- Recursion – used to demonstrate recursive data structure operations, such as tree traversal and recursive searching logic (Week 11).
