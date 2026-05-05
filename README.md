# Dynamic Sky System - Unreal Engine

A real-time day-night cycle system with an intuitive runtime UI for controlling time-of-day in Unreal Engine.

![Dynamic Sky System](https://img.shields.io/badge/Unreal%20Engine-5-black?style=flat&logo=unrealengine)

## 📋 Overview

This project implements a procedural sky system that allows developers to scrub through a complete 24-hour day-night cycle in real-time. Built as a learning project while exploring Unreal Engine's lighting and atmospheric rendering capabilities.

## ✨ Features

- **Real-time Time Control** - Instantly jump to any time of day using an intuitive circular UI
- **Procedural Sky Rendering** - Dynamic atmospheric scattering and celestial positioning
- **Smooth Transitions** - Seamless lighting changes between different times of day
- **Runtime Adjustable** - No need to rebake lighting or wait for time-lapse
- **Visual Feedback** - Color-coded timeline showing day (orange), night (blue), and transition periods

## 🎮 Demo

### Video Demonstration

[https://github.com/karthikumarchyouth-dev/dynamic_sky/blob/main/screenshots/video.mp4](https://github.com/karthikumarchyouth-dev/dynamic_sky/blob/main/screenshots/video.mp4)

*Scrubbing through dawn, day, dusk, and night in seconds*

### Screenshots

**Night Time - Moonlit Scene**

![Night Time](screenshots/night.png)

**Golden Hour - Sunset**

![Sunset](screenshots/sunset.png)

**Daytime - Clear Sky**

![Daytime](screenshots/day.png)

## 🛠️ Built With

- **Engine**: Unreal Engine 5
- **Language**: Blueprints / C++ *(specify which you used)*
- **Rendering**: Procedural sky dome with atmospheric scattering

## 🚀 Getting Started

### Prerequisites

- Unreal Engine 5.x or higher
- Basic understanding of Unreal Engine's lighting system

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/yourusername/dynamic-sky-system.git
   ```

2. Open the project in Unreal Engine

3. Navigate to the main level/map

4. Press Play to test the dynamic sky system

### Usage

1. **UI Control**: Use the circular time-of-day widget in the top-left corner
2. **Drag the Handle**: Click and drag around the circle to change time
3. **Click Anywhere**: Click on the circle to jump to a specific time
4. **Icons**: 
   - ☀️ Sun icon = Noon (12:00)
   - 🌙 Moon icon = Midnight (00:00)
   - 🌅 Sunrise/Sunset icons = Dawn/Dusk

## 📁 Project Structure

```
DynamicSkySystem/
├── Content/
│   ├── Blueprints/
│   │   ├── BP_DynamicSky          # Main sky system blueprint
│   │   └── BP_TimeOfDayUI         # UI widget blueprint
│   ├── Materials/
│   │   └── M_ProceduralSky        # Sky material
│   └── Maps/
│       └── MainLevel              # Demo scene
├── Config/
└── README.md
```

## 🎯 How It Works

The system works by:

1. **Sky Dome**: A procedural material that calculates atmospheric scattering based on sun position
2. **Directional Light**: Rotates and adjusts intensity based on time of day
3. **UI Controller**: Translates circular slider input to time values (0-24 hours)
4. **Blueprint Logic**: Updates sky parameters and light rotation in real-time

## 🔧 Customization

You can customize various aspects:

- **Sky Colors**: Adjust gradient colors in the sky material
- **Transition Speed**: Modify interpolation speed in the main blueprint
- **UI Position**: Reposition the widget in the HUD blueprint
- **Sun/Moon Size**: Scale celestial bodies in the material parameters

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- Inspired by various open-world game lighting systems
- Built while learning Unreal Engine fundamentals
- Thanks to the Unreal Engine community for tutorials and resources

## 📧 Contact

Your Name - [https://github.com/karthikumarchyouth-dev](https://github.com/karthikumarchyouth-dev)

Project Link: [https://github.com/karthikumarchyouth-dev/dynamic_sky](https://github.com/karthikumarchyouth-dev/dynamic_sky)

---

⭐ If you found this project helpful, please consider giving it a star!
