# Outbreak Hunter

An interactive simulation that teaches the **friendship paradox** through a simple outbreak-tracking game. Built for the Hack Club Explorables Challenge.

**Live demo:** [Play Outbreak Hunter](https://amogh-desurkar.github.io/outbreak-hunter/)

## About the Game

A virus is spreading through a town of 60 people connected by friendships. You have **5 test kits** to find an infected person before the outbreak reaches **30 people**. Each negative test advances the simulation by one day, letting the virus spread further.

You play two rounds on the same social network:

1. **Round 1 — Direct testing:** Pick any person on the map to test them directly.
2. **Round 2 — Friend testing:** Pick a person on the map, and the test goes to one of their friends at random instead.

At the end, the outbreak report compares both rounds and explains how the friendship paradox works.

## The Idea Behind It

On average, your friends have more friends than you do. People with lots of connections show up in many different friend lists, while people with few connections appear in only a few. Because of that, choosing a random person's *friend* tends to point you toward a well-connected social hub—which can act as an early warning sign during an outbreak.

## Running Locally

No build tools or dependencies are required. Just open `index.html` in any web browser.

## Tech Stack

- HTML, CSS, and vanilla JavaScript
- HTML5 `<canvas>` for rendering the friendship network
