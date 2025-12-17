# **F1 Cornering & Aerodynamics Simulator**

## 🏎️ **Project Overview**
An interactive simulation platform that models Formula 1 vehicle dynamics, aerodynamics, and cornering physics. Built for the **Modeling and Simulation** module, this project demonstrates computational modeling techniques applied to automotive engineering.

## 📊 **Key Features**

### **Aerodynamic Simulation**
- **Four-component downforce model:** Front wing, rear wing, floor, and diffuser
- **Real-time force calculations:** `F_downforce = ½ × ρ × v² × Area × C_L`
- **Distribution physics:** Front/Rear balance based on aerodynamic center
- **Altitude effects:** Model how Mexico GP (ρ=0.95) differs from Monaco (ρ=1.225)

### **Cornering Physics**
- **Lateral force analysis:** Centripetal force vs. tire grip limits
- **Slip prediction:** Understeer/oversteer based on front/rear balance
- **Maximum corner speed:** Calculate theoretical limits for any radius
- **Small-angle correction:** Realistic driving behavior for gentle corners (<60°)

### **Technical Implementation**
- **Modular architecture:** Clean separation of physics engine, visualization, and UI
- **Interactive interface:** Real-time parameter tuning with immediate feedback
- **Data visualization:** Comprehensive plotting of forces, trajectories, and performance metrics
- **Professional-grade:** Production-ready code structure and documentation

## 🎯 **Educational Value**
### **For Modeling and Simulation Module**
- **Model Implementation:** Converting physical laws into computational algorithms  
- **Parameter Space Exploration:** Building tools to analyze multi-variable systems
- **Numerical Simulation:** Solving motion equations through time-stepping methods
- **Interactive Modeling:** Creating responsive simulations with real-time feedback
- **System Analysis:** Understanding how parameter changes propagate through complex systems

### **Technical Skills Demonstrated**
- **Software Architecture:** Clean separation of physics engine, visualization, and UI
- **Algorithm Design:** Numerical integration, force calculations, slip detection logic
- **Data Visualization:** Real-time plotting of forces, trajectories, and performance metrics
- **User Experience:** Designing intuitive controls for complex parameter tuning
- **Cross-domain Application:** Applying CS techniques to automotive engineering problems

### **Computational Thinking**
- **Abstraction:** Reducing complex F1 physics to essential mathematical models
- **Decomposition:** Breaking down vehicle dynamics into independent subsystems
- **Algorithmic Design:** Implementing efficient calculations for real-time simulation
- **Validation:** Comparing simulation outputs against expected physical behavior

## 🏗️ **Project Architecture**

### **Modular Structure**
```
f1_simulator/
├── app.py                    # Main Streamlit application (UI layer)
├── physics_engine.py        # Physics calculations (model layer)
├── visualization.py         # Plotting functions (view layer)
├── requirements.txt         # Dependencies
├── README.md               # Documentation
├── docs/                   # Supporting materials
│   ├── presentation.pptx   # Project presentation
│   └── presentation.pdf    # PDF version
└── images/                 # Screenshots and diagrams
```

### **Technical Stack**
- **Framework:** Streamlit for interactive web interface
- **Computation:** NumPy for numerical operations and linear algebra
- **Visualization:** Matplotlib for scientific plotting
- **Version Control:** Git & GitHub for collaborative development
- **Deployment:** Streamlit Cloud (optional) for web hosting

## 🚀 **Getting Started**

### **Prerequisites**
```bash
Python 3.8+
pip install streamlit numpy matplotlib
```

### **Installation & Running**
```bash
# Clone repository
git clone https://github.com/wassimFares/F1-Aerodynamics-Simulator.git
cd F1-Aerodynamics-Simulator

# Install dependencies
pip install -r requirements.txt

# Launch application
streamlit run app.py
```

## 🧮 **Physics Models Implemented**

### **Core Equations**
1. **Aerodynamics:** `F_aero = 0.5 × ρ × V² × S × CL`
2. **Centripetal Force:** `F_lat = m × V² / R`
3. **Friction Limit:** `F_friction_max = μ × (m × g + F_downforce)`
4. **Acceleration:** `a = (F_engine - F_drag - F_roll) / m`
5. **Small-Angle Correction:** Reduced grip usage for angles < 60°

### **Special Features**
- **Front/Rear distribution:** 45/55 weight bias typical for F1
- **Aero component balance:** Each element contributes differently to axles
- **Slip modeling:** Understeer/oversteer based on force margins
- **Dynamic drag:** Speed-dependent aerodynamic resistance

## 📈 **Usage Examples**

### **Circuit Analysis**
```python
# Monaco (high downforce)
ρ = 1.225, S_fw = 1.2, CL_fw = 1.0, R = 15m, angle = 90°

# Monza (low downforce)  
ρ = 1.225, S_fw = 0.8, CL_fw = 0.6, R = 100m, angle = 180°

# Mexico (altitude compensation)
ρ = 0.95, S_fw = 1.2, CL_fw = 1.0  # Monaco setup for thin air
```

### **Understanding Trade-offs**
1. Increase downforce → Better cornering but more drag
2. Stiffer front balance → More understeer tendency
3. Higher entry speed → Risk of exceeding grip limits
4. Larger wings → More downforce but higher drag penalty

## 👨‍💻 **Development Insights**

### **Software Engineering Principles Applied**
- **Separation of Concerns:** Physics, visualization, and UI in separate modules
- **Clean Code:** Descriptive function names, comprehensive comments, consistent formatting
- **Modular Design:** Reusable components that can be extended independently
- **Error Handling:** Graceful degradation and informative error messages
- **Performance:** Optimized calculations for real-time interactivity

### **Challenges Overcome**
- **Physics Accuracy:** Balancing simplification with realistic behavior
- **Real-time Performance:** Ensuring calculations complete within frame budget
- **User Experience:** Creating intuitive controls for complex parameter spaces
- **Visual Clarity:** Presenting multi-dimensional data in understandable formats

## 🎓 **Academic Context**

### **Modeling and Simulation Module Relevance**
This project demonstrates the complete modeling and simulation workflow:
1. **Problem Formulation:** Define F1 cornering and acceleration physics
2. **Mathematical Modeling:** Translate physics to equations and algorithms
3. **Implementation:** Code the models with proper software architecture
4. **Simulation:** Run virtual experiments with varying parameters
5. **Analysis:** Interpret results and validate against expected behavior
6. **Presentation:** Communicate findings through interactive visualization

### **Individual Contributions**
- **Full-stack development:** From physics modeling to UI implementation
- **Cross-disciplinary research:** Integrating automotive engineering with CS principles
- **Documentation:** Comprehensive README, code comments, and presentation materials
- **Testing & Validation:** Ensuring physical accuracy and computational stability

## 🙏 **Acknowledgments**

### **Academic**
- **Professors and teaching staff** of the Modeling and Simulation module for guidance and feedback
- **Formula 1 engineering documentation** for inspiration on real-world simulation challenges
- **Open-source community** for Streamlit, NumPy, and Matplotlib libraries

### **Inspiration**
- **Formula 1 teams** for demonstrating the power of computational simulation in modern engineering
- **Computational science pioneers** who bridge the gap between theoretical physics and practical implementation
- **The intersection of sports and technology** where cutting-edge CS meets real-world performance challenges

---

**Note:** This is an educational simulation project. Real F1 engineering involves proprietary models and significantly more complex physics. The implementation presented here focuses on core principles for learning purposes while maintaining computational accuracy and software engineering best practices.

*"While drivers battle on track, engineers war in the factory" – This simulator reveals that hidden engineering battle.*
