# Stroop Reaction Time Experiment

This project runs, simulates, and analyzes a classic **Stroop cognitive psychology experiment** 
using Python.

The Stroop effect demonstrates how **conflicting visual input slows reaction time**. 
In this experiment, participants have to identify the **color of a word**, instead of 
the word itself. When the word and its display color conflict (e.g., the word *RED* 
displayed in the color blue), reaction times tend to be slower.

Read more about the Stroop effect *[here](https://www.apa.org/research-practice/conduct-research/stroop-effect)*

### This project includes tools to:

- Run a full-screen visual Stroop experiment
- Generate Stroop trials
- Record participant responses
- Simulate experimental data
- Store results in JSON
- Analyze differences in reaction time between conditions (congruent/incongruent)

---

## Experiment Overview

Each trial presents a **word stimulus** and a **display color**.

The participant must respond with the **display color**, not the word.

### Congruent

**WORD:** RED

**Color:** red

### Incongruent

**WORD:** RED

**Color:** yellow

Reaction times for incongruent trials are typically **longer** due to cognitive interference.

---

## Running/Simulating the Experiment

There are three ways to use this project. Run all of the commands from the main project folder.

### 1. Visual experiment

```
python run_visual_experiment.py
```

Words appear on a full screen in color, and the participant presses **R**, **B**, **G**, or **Y** 
for the color they see. Press **Esc** to quit early without saving.

- 8 practice trials, which aren't saved
- 48 real trials, half congruent and half incongruent, in a random order
- Average reaction times and the Stroop effect are shown at the end, using correct answers only

This version uses `tkinter`, which comes with most Python installations.

**Results are saved to:** 'results/visual_stroop_results.json'

### 2. Manual experiment in the terminal

Each word is printed in color in the terminal, and the participant types the color they see, not the word. 
Reaction times include the time it takes to type, so the visual experiment is more accurate.

To run the manual version, uncomment `run_experiment(50)` at the bottom of `run_experiment.py` 
and comment out `simulate_experiment(40, 20)`. Then run:

```
python run_experiment.py
```

**Results are saved to:** 'results/manual_entry_stroop_results.json'

### 3. Automated experiment with simulated data

`run_experiment.py` runs this version by default:

```python
simulate_experiment(40, 20)
```

40 participants × 20 trials = 800 trials

Participants are automatically generated:

P01 P02 P03 ... P40

The reaction times are randomly generated, and incongruent trials are set to be slower. This data is 
for testing the project and isn't evidence of the Stroop effect.

**Results are saved to:** 'results/automated_entry_stroop_results.json'

---

## Testing

This project uses **pytest**. To install it and run the tests:

```
pip install -r requirements.txt
python -m pytest
```

---

## Concepts

This project combines **computer science** and **cognitive psychology** concepts, including:

- Experimental design
- Behavioral data collection
- Reaction time analysis
- Graphical user interfaces (tkinter)
- Automated testing (pytest)
- JSON data storage
- Simulation of experimental datasets

---

## Improvements

One possible improvement is:
- **Reaction time distribution graphs**
  - The data could be presented with graphs.
  Reaction time distributions could be plotted on a bar chart or histogram 
  to show the differences between congruent and incongruent trials and 
  help visualize the experiment results more clearly.

---

### Author

Piper Hanrahan

Psychology Major, Computer Science Minor

Ithaca College

Stroop Reaction Time - GitHub: https://github.com/pkacy/stroop-reaction-time-experiment

GitHub Profile: https://github.com/pkacy

---

*This project is for educational and research purposes.*
