# 🚀 Projectile Motion Calculator

Gradio is a web application that calculates and visualizes projectile trajectories based on physics' projectile motion formulas using vibe coding.

## 📊 Features

- **Real-time trajectory calculation**: Visualize projectile trajectories based on initial velocity and launch angle
- **Detailed analysis**: Automatically calculate flight time, range, and maximum height
- **Multiple graphs**: Provides trajectory, height-time, distance-time, and velocity component graphs
- **Example settings**: Pre-configured examples such as soccer balls, cannonballs, and basketballs
- **Interaction**: Real-time parameter adjustment and result verification

## 🔬 Physics formulas

### Position equation
- x = ut cos θ (horizontal position)
- y = ut sin θ - ½gt² (vertical position)

### Orbit equation
- y = x tan θ - g/(2u² cos² θ) × x²

### Key calculated values
- **Flight time**: T = 2u sin θ / g
- **Range**: R = u² sin 2θ / g
- **Maximum Height**: H = u² sin² θ / (2g)

Where:
- u: Initial velocity (m/s)
- θ: Launch angle (degrees)
- g: Gravitational acceleration (m/s²)
- t: Time (s)

## 🛠️ Installation and Running

### 1. Install required packages
```bash
pip install -r requirements.txt
```

### 2. Run the application
```bash
python run_app.py
```

### 3. Access from a web browser
- The browser will open automatically, or
- Access http://localhost:7860

## 📝 Usage

1. **Initial velocity**: Set from 1-100 m/s
2. **Launch angle**: Set from 1-89 degrees
3. **Gravitational acceleration**: Default is 9.81 m/s² (Earth gravity)
4. Click the **Calculate** button or update in real time.
5. Test predefined scenarios with the **Set Example** button.

## 📈 Output Graph

1. **Projectile Trajectory**: Compare the time-based trajectory with the orbital equation trajectory.
2. **Height vs. Time**: Height change over time.
3. **Horizontal Distance vs. Time**: Horizontal distance traveled over time.
4. **Mark Key Points**: Highlight the maximum height and range points.

## 🎯 Example Scenarios

- **Soccer Kick**: Initial speed 15 m/s, launch angle 30°
- **Cannonball**: Initial speed 50 m/s, launch angle 45°
- **Basketball Shot**: Initial speed 8 m/s, launch angle 60°

## 📚 Technology Stack

- **Python**: Main programming language
- **Gradio**: Web interface framework
- **NumPy**: Numerical calculations
- **Plotly**: Interactive Graph Generation
- **Matplotlib**: Graph Support

## 🔍 File Structure

```
vibe_calc/
├── projectile_motion.py # Main calculation and UI logic
├── run_app.py # Application launch script
├── requirements.txt # List of required packages
└── README.md # This file
```

## 🤝 Contribute

This project was created for educational purposes. Improvements and bug reports are always welcome!

## 📄 License

MIT License - Free to use, modify, and distribute.
