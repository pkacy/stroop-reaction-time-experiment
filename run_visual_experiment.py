import json, random, time
import tkinter as tk
from tkinter import simpledialog
from stroop_experiments import (experiment_words, determine_condition, record_trial_result,
                                calculate_average_reaction_times, save_results_to_json)

visual_result_file = "results/visual_stroop_results.json"

practice_trials = 8
real_trials = 48     # half congruent, half incongruent

keys = {"r": "red", "b": "blue", "g": "green", "y": "yellow"}
screen_colors = {"red": "#ff4040", "blue": "#4d8dff", "green": "#2ecc55", "yellow": "#ffe14d"}
background = "black"

fixation_ms = 500     # how long the + shows before each word
blank_ms = 250        # short blank screen after the +
feedback_ms = 600     # practice only


def generate_balanced_trials(num_trials):
    """
    Generates a shuffled list of trials, half congruent and half incongruent.

    generate_trial() picks the word and color at random, so only about 1 in 4 trials
    is congruent. Both conditions need the same number of trials to compare them fairly.

    :param num_trials: number of trials, as an even int.
    :return: list of dicts with keys word, color, and condition.
    :raises: ValueError if num_trials is not a positive even number.
    """

    if num_trials < 2 or num_trials % 2 != 0:
        raise ValueError("Number of trials must be a positive even number")

    trials = []

    for i in range(num_trials // 2):
        color = experiment_words[i % len(experiment_words)]
        other_words = [word for word in experiment_words if word != color]

        for word in [color, random.choice(other_words)]:
            trials.append({"word": word, "color": color, "condition": determine_condition(word, color)})

    random.shuffle(trials)
    return trials


def summarize(results):
    """
    Writes the message shown at the end. Only correct trials count toward the averages.

    :param results: list of trial result dicts.
    :return: summary, as a str.
    """

    correct = [trial for trial in results if trial["correct"]]
    message = "You got " + str(len(correct)) + " of " + str(len(results)) + " right."

    if len({trial["condition"] for trial in correct}) < 2:
        return message + "\n\nThere weren't enough correct answers to compare."

    averages = calculate_average_reaction_times(correct)
    difference = round((averages["incongruent"] - averages["congruent"]) * 1000)

    return (message + "\n\nMatching: " + str(round(averages["congruent"] * 1000)) + " ms"
            + "\nConflicting: " + str(round(averages["incongruent"] * 1000)) + " ms"
            + "\n\nStroop effect: " + str(difference) + " ms")


class StroopWindow:
    """Shows the trials one at a time and records which key is pressed and how fast."""

    def __init__(self, root, participant):
        self.root = root
        self.participant = participant
        self.practice = generate_balanced_trials(practice_trials)
        self.real = generate_balanced_trials(real_trials)
        self.trials = self.practice
        self.trial_num = 0
        self.results = []
        self.start = None     # only has a time while a word is on the screen
        self.next_step = None     # what the space bar does right now

        root.title("Stroop Experiment")
        root.configure(bg=background)
        root.geometry(str(root.winfo_screenwidth()) + "x" + str(root.winfo_screenheight()) + "+0+0")
        root.attributes("-fullscreen", True)
        self.label = tk.Label(root, bg=background, fg="white", justify="center")
        self.label.place(relx=0.5, rely=0.5, anchor="center")
        root.bind("<Key>", self.key_pressed)
        root.bind("<Escape>", lambda event: root.destroy())
        root.focus_force()

        self.show_message("Press the key for the COLOR of the word.\nIgnore what the word says.\n\n"
                          "R = red     B = blue     G = green     Y = yellow\n\n"
                          "Go as fast as you can without making mistakes.\n"
                          "You'll do " + str(practice_trials) + " practice trials first.\n\n"
                          "Press space to start, or Esc to quit.", self.show_fixation)

    def show_message(self, text, next_step):
        self.label.config(text=text, fg="white", font=("Arial", 26))
        self.next_step = next_step

    def show_fixation(self):
        self.label.config(text="+", fg="white", font=("Arial", 60))
        self.root.after(fixation_ms, self.show_blank)

    def show_blank(self):
        self.label.config(text="")
        self.root.after(blank_ms, self.show_word)

    def show_word(self):
        trial = self.trials[self.trial_num]
        self.label.config(text=trial["word"].upper(), fg=screen_colors[trial["color"]], font=("Arial", 110, "bold"))
        self.root.update_idletasks()     # draw the word before starting the timer
        self.start = time.perf_counter()

    def key_pressed(self, event):
        now = time.perf_counter()
        key = event.keysym.lower()

        if self.start is not None and key in keys:
            reaction_time = round(now - self.start, 3)
            self.start = None
            self.save_response(keys[key], reaction_time)
        elif key == "space" and self.next_step is not None:
            step = self.next_step
            self.next_step = None
            step()

    def save_response(self, response, reaction_time):
        trial = self.trials[self.trial_num]
        self.trial_num += 1

        if self.trials is self.practice:
            correct = response == trial["color"]
            self.label.config(text="Correct" if correct else "It was " + trial["color"],
                              fg="white", font=("Arial", 40))
            self.root.after(feedback_ms, self.next_trial)
        else:
            self.results.append(record_trial_result(self.participant, trial["word"], trial["color"],
                                                    trial["condition"], response, reaction_time))
            self.next_trial()

    def next_trial(self):
        if self.trial_num < len(self.trials):
            self.show_fixation()
        elif self.trials is self.practice:
            self.trials = self.real
            self.trial_num = 0
            self.show_message("Practice is done.\n\nNow for the real " + str(real_trials)
                              + " trials. You won't see if you're right.\n\nPress space to start.", self.show_fixation)
        else:
            self.finish()

    def finish(self):
        try:
            with open(visual_result_file, "r") as f:
                all_results = json.load(f)
        except FileNotFoundError:
            all_results = []

        save_results_to_json(all_results + self.results, visual_result_file)
        self.show_message(summarize(self.results) + "\n\nPress space to close.", self.root.destroy)


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    participant = simpledialog.askstring("Stroop Experiment", "Participant ID (like P01):", parent=root)

    if participant and participant.strip():
        root.deiconify()
        StroopWindow(root, participant.strip())
        root.mainloop()
