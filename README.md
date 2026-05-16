# 🔷 Maze Solver using A* Search Algorithm

> Syntecxhub AI Internship — Week 1, Project 1

A Python-based intelligent maze solving system using the **A* (A-Star) Search Algorithm** with animated visualization and optimized pathfinding.

This project demonstrates how Artificial Intelligence search algorithms can efficiently find the shortest path inside a maze while visually displaying the exploration process.

---

# 🚀 Features

- ✅ A* Search Algorithm implementation
- ✅ Manhattan Distance heuristic
- ✅ Animated maze solving visualization
- ✅ Intelligent shortest path detection
- ✅ Search exploration visualization
- ✅ Optimized pathfinding logic
- ✅ Interactive graphical maze window
- ✅ Start and Goal node markers
- ✅ Clean UI using `pyamaze`
- ✅ Path length and search statistics

---

# 🧠 What is A* Search?

A* (A-Star) is one of the most efficient and widely used pathfinding algorithms.

It is commonly used in:
- Robotics
- GPS navigation
- Video games
- Autonomous systems
- AI simulations

The algorithm calculates:

```math
f(n) = g(n) + h(n)
```

Where:

- **g(n)** → actual distance traveled from start
- **h(n)** → estimated distance to goal (heuristic)
- **f(n)** → total estimated cost

This project uses the **Manhattan Distance** heuristic:

```math
h(n) = |x1 - x2| + |y1 - y2|
```

---

# 🎨 Visualization

## Color Representation

| Color | Meaning |
|---|---|
| 🟦 Cyan | Explored nodes |
| 🟨 Yellow | Shortest path |
| 🟩 Green | Start node |
| 🟥 Red | Goal node |

---

# 📂 Project Structure

```text
MazeSolver/
│
├── MazeSolver.py
├── README.md
└── requirements.txt
```

---

# ⚙️ Technologies Used

- Python 3
- pyamaze
- PriorityQueue

---

# 📦 Installation

## 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/SyntexHub-1-MazeSolver.git
```

## 2. Open Project Folder

```bash
cd SyntexHub-1-MazeSolver
```

## 3. Install Dependencies

```bash
pip install pyamaze
```

---

# ▶️ Run Project

```bash
python MazeSolver.py
```

---

# 🖥️ Output

The program:

1. Generates a maze
2. Runs A* search algorithm
3. Animates explored nodes
4. Displays shortest path
5. Shows path statistics

---

# 📊 Algorithm Workflow

```text
Create Maze
     ↓
Initialize A*
     ↓
Explore Nodes
     ↓
Calculate Costs
     ↓
Find Optimal Path
     ↓
Visualize Solution
```

---

# 📸 Project Preview

Add screenshots or GIFs of your maze visualization here.

---

# 🎯 Internship Objective

This project was developed as part of the:

**Syntecxhub Artificial Intelligence Internship Program**

The objective was to build an intelligent maze-solving system using AI search algorithms and visualization techniques.

---

# 👨‍💻 Author

**Sarvesh Dhamane**

- AI Internship Project
- Python Developer
- Artificial Intelligence Enthusiast

---

# ⭐ Future Improvements

- Dynamic maze sizes
- Performance benchmarking
- Multiple heuristic comparisons
- Dijkstra vs A* comparison
- Real-time controls
- Advanced maze generation algorithms
- Export maze images/videos

---

# 📜 License

This project is developed for educational and internship purposes.

