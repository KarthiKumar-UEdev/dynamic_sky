# Dynamic Sky

Day, night, weather, seasons and moon phases for any Unreal Engine 5.6 level. No C++ needed.

![The control panel](Resources/ControlPanel.png)

## Quick start
1. Copy the `DynamicSky` folder into your project's `Plugins` folder and restart Unreal.
2. Click the **Dynamic Sky** button in the toolbar, or choose **Tools > Dynamic Sky**.
3. Click **Add sky to level**. If the panel says the level already has a sun, delete the old sun, sky light, sky
   atmosphere, fog and clouds.
4. Pick a time and a weather. The viewport shows the result straight away.
5. Press Play. Press **P**, or click **Sky controls**, to change the sky while playing.

To see everything at once, open `DynamicSky Content/Maps/L_DynamicSkyDemo` and press Play. (Turn on **Show Plugin
Content** in the Content Browser settings to see the plugin's folder.)

## The control panels
The editor panel and the in-game panel have the same controls.

| Part | What it does |
| --- | --- |
| Time of day | Drag the slider, or jump to sunrise, noon, sunset or midnight |
| Weather | One click for clear, cloudy, rain, storm, snow or none |
| Climate and seasons | Seasons, temperature, and weather that changes by itself |
| Moon | Choose the phase, or let it change each night |
| In the viewport (editor) | Show or hide the weather without pressing Play |

- Editor changes can be undone with Ctrl+Z and are saved with the level.
- Previewing weather keeps your level's own light and fog values safe. Turn **Show weather here** off before editing the
  sun, sky light or fog by hand.
- `ShowControlPanel` and `PanelKey` on the sky actor turn the in-game panel off or change its key. Turn it off for a
  finished game if players should not control the sky.

The rest of this page covers every setting. **Show all settings** in the editor panel takes you to them.

## Time
| Setting | What it does |
| --- | --- |
| `TimeOfDay` | Hour, 0 to 24 |
| `AutoTime` | Time moves by itself during play |
| `DayLengthMinutes` | Real minutes for a full day |
| `SkyUpdateInterval` | Seconds between sky updates while time runs. Higher is cheaper |
| `TwilightHours` | How long the night sky takes to fade in and out |
| `ShowTimeWidget` | Create the time slider when play starts |

## Weather
Set `StartingWeather`, or call `SetWeather` during play with a preset and a blend time in seconds.
Leave the preset empty to return to the level's own look.

Presets are in `DynamicSky Content/Weather`: Clear, Cloudy, Rain, Storm, Snow. Rain and
Storm have falling rain; Storm also has lightning. Snow has
snowfall and builds up on the ground. To make your own, duplicate a preset and edit its values.
Cloud coverage and density need `CloudMode` set to Volumetric Cloud.

In the editor, use the control panel to preview weather in the viewport.

## Rain and lightning
Set `RainAmount` (0 to 1) and `LightningPerMinute` in a weather preset. On the sky actor:

| Setting | What it does |
| --- | --- |
| `WetSeconds`, `DrySeconds` | How fast the ground gets wet and dries. Puddles take twice as long |
| `RainWind` | Sideways rain speed in cm per second. Set it before the rain starts |
| `WetGround` | Wet surfaces and puddles near the camera. No material changes needed |
| `RainShelter` | Keeps rain and wetness out from under roofs |
| `LightningBrightness` | Flash strength. 0 turns flashes off |

- To keep an object dry, turn off **Receives Decals** on its mesh.
- Shelter covers 50 m around the camera and refreshes as the camera moves, so a roof that moves by itself is not tracked.
- There is no sound. Play thunder from the `OnLightning` event.
- Use one sky actor per level; rain settings are shared by all materials.

## Snow
Set `SnowAmount` (0 to 1) in a weather preset. On the sky actor:

| Setting | What it does |
| --- | --- |
| `SnowSeconds`, `MeltSeconds` | How fast the ground turns white and melts |
| `SnowWind` | Sideways drift in cm per second. Set it before snow starts |
| `SnowCover` | Snow builds up on surfaces that face up |
| `AffectFoliage` | Snow and wetness also show on painted foliage during play |
| `PlayerFootprints` | The player's character leaves footprints |

- Footprints for other characters: add the `BP_SnowFootprints` component. If the feet are not called `foot_l` and `foot_r`, set
  `LeftFootBone` and `RightFootBone`.
- Characters other than the player turn white in snow. Turn off **Receives Decals** on their mesh to stop that.
- Snow is a surface effect. It does not raise the ground.

## Climate
Turn on `UseClimate` and `AutoTime`, then pick a `Climate`: Temperate, Tropical, Desert or Arctic, in
`DynamicSky Content/Climate`. To make your own, duplicate one and edit its temperatures and weather chances.

| Setting | What it does |
| --- | --- |
| `DayOfYear`, `DaysPerSeason` | Starting day and season length. Day 1 is the first day of spring |
| `AutoWeather`, `WeatherChangeHours` | Let the climate choose the weather, and how often |
| `WeatherBlendSeconds` | Real seconds to blend between weathers |
| `SnowTemperature` | Rain falls as snow at or below this temperature |
| `ClearWeather` to `SnowWeather` | Which preset is used for each kind of weather |

- Days are longer in summer. The sky moves `DawnTime` and `DuskTime` during play.
- Snow does not melt at or below 0 C.
- A new day starts when time passes midnight by itself, not when the slider is dragged.
- `Temperature` holds the current value. Your own materials can read `Temperature` and `SeasonProgress` (0 to 4, spring to
  winter) from `MPC_Weather`, for example to colour leaves.

## Moon phases
Turn on `UseMoonPhases` to have the moon change over `MoonCycleDays`. Works with or without climate. Moonlight follows the phase, so
new moon nights are very dark. `MoonPhase` sets the starting phase, or a fixed one: 0 is new, 0.5 is full.

## Blueprint functions and events
- Functions: `SetTimeOfDay`, `SetAutoTime`, `SetWeather`, `SetUseClimate`, `SetClimate`, `TriggerLightning`, `SetDay`, `SetSeason`, `SetMoonPhase`, `ChooseWeather`,
  `GetSeason`, `GetYearProgress`, `GetNightBlend`, `UpdateSky`
- Events: `OnSunrise`, `OnSunset`, `OnWeatherChanged`, `OnLightning`, `OnDayChanged`, `OnSeasonChanged`
