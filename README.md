# **F1 Cornering & Aerodynamics Simulator**

## 🏎️ **Project Overview**
An interactive simulation platform that models Formula 1 vehicle dynamics, aerodynamics, and cornering physics. This project demonstrates computational modeling techniques applied to automotive engineering.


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

## 🔍 **Technical Insights**

### **Factory Scale Context**
- **Real F1 teams:** 800-1,000 engineers per team
- **Simulation hours:** 20,000+ CPU hours per car development
- **Our model:** Demonstrates core principles used by these teams

### **Key Parameters**
- **α (alpha):** Front weight distribution ratio (0.45 = 45% front)
- **μ (mu):** Tire friction coefficient (1.6 for slick tires)
- **ρ (rho):** Air density (1.225 kg/m³ at sea level)
- **C_L:** Lift coefficient (negative for downforce)

## 🚧 **Assumptions & Limitations**

### **Simplifications Made**
- 2D simulation (no elevation changes like Eau Rouge)
- Constant friction coefficient (no thermal tire model)
- Quasi-static equilibrium (no dynamic weight transfer)
- Instantaneous downforce (no aerodynamic lag)
- Simplified slip model (linear radius increase)

### **Real F1 vs Our Model**
| Aspect | Real F1 | Our Model |
|--------|---------|-----------|
| Tire model | Thermal, wear, pressure | Constant μ |
| Aero | 3D CFD, stall effects | 2D, no stall |
| Suspension | Dynamic, aeroelastic | Rigid |
| Driver | Adaptive, feedback loop | Preset inputs |

## 📚 **Presentation Points**

### **Module Relevance**
1. **Modeling:** Translating physics laws into code
2. **Simulation:** Running virtual experiments
3. **Validation:** Comparing with expected behaviors
4. **Analysis:** Interpreting simulation results

### **Key Demonstrations**
- **Air density impact:** Why Mexico runs Monaco-spec wings
- **Small-angle physics:** Why 10° kinks don't use max grip
- **Force margins:** Identifying performance bottlenecks
- **Trade-off analysis:** Downforce vs drag optimization

## 🙏 **Acknowledgments**
- Formula 1 teams for inspiring real-world engineering challenges
- Professors and teaching staff of Modélisation et Simulation
- Open-source community for Streamlit, NumPy, and Matplotlib

---

**Disclaimer:** This is an educational simulation. Real F1 engineering involves vastly more complex models and proprietary data. The physics presented here are simplified for educational purposes.

*"While drivers battle on track, engineers war in the factory" – This simulator reveals that hidden engineering battle.*