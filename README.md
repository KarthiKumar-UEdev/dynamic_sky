# Dynamic Sky

A plugin for Unreal Engine 5.6 that gives any level a day and night cycle, weather, seasons and moon phases, with one
simple control panel in the editor and in the game. It is made entirely with Blueprints and materials, so there is
nothing to compile.

![The in-game control panel in the demo map](Plugins/DynamicSky/Resources/ControlPanel.png)

## Features

- **Time of day:** drag a slider or let time pass by itself. Sun, moon and stars follow.
- **Weather:** clear, cloudy, rain, storm and snow, with smooth changes between them.
- **Rain:** wet ground, puddles with ripples, and lightning. Rain stays out from under roofs.
- **Snow:** builds up on the ground, melts later, and characters leave footprints.
- **Climate:** seasons, temperature and weather that changes by itself. Temperate, tropical, desert and arctic are included.
- **Moon phases:** from new to full moon, with matching moonlight.
- **Control panel:** the same controls in the Unreal Editor and in the game.

## Use the plugin in your own project

You need Unreal Engine 5.6.

1. Get this repository:
   ```bash
   git clone https://github.com/KarthiKumar-UEdev/dynamic_sky.git
   ```
   It is a large download, because it also holds the demo project's landscape and grass.
2. Copy the `Plugins/DynamicSky` folder into your own project's `Plugins` folder. Create `Plugins` if it is not there.
3. Restart Unreal, then click **Dynamic Sky** in the toolbar, or choose **Tools > Dynamic Sky**.
4. Click **Add sky to level**, and pick a time and a weather.

While playing, press **P** or click **Sky controls** to change the sky.

The [plugin guide](Plugins/DynamicSky/README.md) explains every setting, how to make your own weather and climates, and
how to use the sky from your own Blueprints.

## Try the demo project

1. Open `dynamic_sky.uproject` in Unreal Engine 5.6.
2. The grass landscape, `MainMap`, opens by itself. Press Play.
3. For a small level that shows rain, puddles, snow and shelter clearly, open `L_DynamicSkyDemo` from the plugin's `Maps`
   folder. Turn on **Show Plugin Content** in the Content Browser settings to see it.

## Pictures and video

These show the first version, before weather was added: [watch the video on YouTube](https://youtu.be/7LFum09fmQQ).

| Night | Sunset | Day |
| --- | --- | --- |
| ![Night](screenshots/night.png) | ![Sunset](screenshots/sunset.png) | ![Day](screenshots/day.png) |

## What is in this repository

| Folder | What it holds |
| --- | --- |
| `Plugins/DynamicSky` | The plugin. This is all you need for your own project |
| `Content/Maps` | `MainMap`, the demo landscape |
| `Content/PN_GrassLibrary`, `StarterContent`, `ThirdPerson`, `Cine_Cam` | Assets the demo project uses. The plugin does not need them |
| `Config` | Settings for the demo project |

## Known limits

- Tested in the Unreal Editor and in a packaged Windows game (Development build). A Shipping build has not been tested yet.
- There are no weather sounds. The plugin has an event for each lightning strike, so you can play your own thunder.
- Snow is a surface effect and does not raise the ground.

## Contributing

This is a learning project, and suggestions are welcome. Open an issue, or fork the repository and send a pull request.

## Contact

Karthi Kumar S - [github.com/KarthiKumar-UEdev](https://github.com/KarthiKumar-UEdev)
