
# Digital Weather Simulator

## Author
Genesis Valdez

## Repository
https://github.com/Gen20042/digital-weather-simulator

## Demonstration Video
[YouTube link will be added here]

## Description
My project is an interactive digital weather simulator created using Python and Pygame. It allows users to experience three different weather conditions: rain, snow, and sunshine. Each weather condition has its own animations, colors, and scenery.

The purpose of this project is to combine programming, animation, and visual design to create an interactive digital artwork.

## Features

- Rain Animation: Animated raindrops fall at different speeds with dark clouds and a purple sky.
- Snow Animation: Snowflakes fall slowly with side-to-side movement and a snowy landscape.
- Sunshine Animation: A bright sun with rotating rays and moving white clouds.
- Interactive Controls: Users can switch between the three weather conditions using their keyboard.
- Changing Landscape: Mountains, hills, and trees change colors depending on the selected weather.
- User Interface: Displays the project title, current weather condition, and keyboard instructions.
- Background Audio: Each weather condition has its own background sound that automatically changes when the user switches between weather conditions.
- Mute and Unmute: Users can turn the background audio on or off using the M key.
- Animated Duck Characters: Three original dancing duck animations created in Procreate. The duck changes its accessories depending on the selected weather, including an umbrella for rain, a beanie and scarf for snow, and sunglasses for sunshine.

## Keyboard Controls

- 1: Rain
- 2: Snow
- 3: Sunshine
- M: Mute or unmute background audio
- ESC: Exit the program

## Project Files

- src/project.py: Contains the main Python code, weather animations, landscape, and user interface.
- requirements.txt: Lists the third-party library needed to run the program.
- proposal.md: Contains my original project proposal, planned features, challenges, and milestones.
- README.md: Explains the completed project and how to use it.
- assets/sounds/: Contains the background audio files for rain, snow, and sunshine.
- assets/images/: Contains three original animated GIFs created in Procreate for each weather condition.

## Installation

Install the required library using:

`python3 -m pip install -r requirements.txt`

Run the program from the main repository folder using:

`python3 src/project.py`

## Design Considerations

I wanted my project to have a simple, colorful, and relaxing appearance. I used different pastel colors to represent each weather condition and added mountains, hills, and trees to make the animations more visually interesting.

I also added a lavender navigation panel to help users understand how to interact with the program. The current weather condition is displayed at the top, and the selected weather option is highlighted at the bottom.

I also wanted to make my project more personal and entertaining by including a duck character that I originally created and animated in Procreate. I designed three versions of the duck with different accessories to match each weather condition. I used Pillow and Pygame to display the original animations inside my weather simulator.

## Challenges

One challenge I experienced was arranging the order of the drawing functions. When I added the landscape, some of the weather animations disappeared. I fixed this by changing the order in which the landscape and weather effects were drawn.

I also learned how to use keyboard inputs, random particle movement, and mathematical functions to create different animations.

## Future Improvements

In the future, I would like to add more weather conditions, such as thunderstorms and fog. I would also like to include clickable navigation buttons, adjustable audio volume, and smoother transitions between weather conditions.

## Audio Credits

## Audio Credits

- Rain: "20260531 Raining in Bangkok 01" by kijjaz
  - Source: https://freesound.org/people/kijjaz/sounds/856405/
  - License: CC0

- Snow: "FX Blizzard (JH).wav" by Johnnie_Holiday
  - Source: https://freesound.org/people/Johnnie_Holiday/sounds/700233/
  - License: CC0

- Sunshine: "Sunny California neighbourhood spring and summer birds.MP3" by eric5335
  - Source: https://freesound.org/people/eric5335/sounds/343043/
  - License: CC BY-NC 3.0
  - License URL: https://creativecommons.org/licenses/by-nc/3.0/
  - For noncommercial use only.

All audio files were renamed for use in the simulator, with playback volume adjusted through Python.
