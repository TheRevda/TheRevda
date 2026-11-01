# Marsh Crossing

Guide a Fenrunner from the reedbed to its nesting island before nightfall. Take the short tidal channel or climb the ridge. The channel closes at high tide, and waiting restores stamina while advancing the tide.

## Play

Download this folder and run `python crossing.py` with Python 3.10 or later. Type a listed destination or `wait`. Try `python crossing.py --tide high` to start with the shortcut closed.

## Design and verification

The tide advances one phase after every legal move. Crossing costs use the phase at departure. Waiting on a channel tile is allowed. Reaching the island on turn five counts as a win. In the low-tide scenario, try `channel` followed by `island`. Starting at high tide, compare waiting for the shortcut with taking the ridge immediately.

Run `python -m unittest -v` from this folder. Tests enumerate every legal path from all four starting phases, check stamina bounds, and cover channel closures and final-turn arrivals.

This, standalone text prototype explores a possible migration mechanic for Fenrunner. It uses fictional balance values and has no Alderon SDK dependency or in-game integration.
