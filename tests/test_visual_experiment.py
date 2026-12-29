from run_visual_experiment import *
import pytest

def test_generate_balanced_trials():
    """
    generate_balanced_trials(num_trials) should return the right number of trials,
    half congruent and half incongruent, with each color used equally in both
    """

    trials = generate_balanced_trials(48)
    assert len(trials) == 48

    for condition in ["congruent", "incongruent"]:
        colors = [trial["color"] for trial in trials if trial["condition"] == condition]
        assert len(colors) == 24
        for color in experiment_words:
            assert colors.count(color) == 6

    for trial in trials:
        assert trial["condition"] == determine_condition(trial["word"], trial["color"])

    with pytest.raises(ValueError):
        generate_balanced_trials(7)
    with pytest.raises(ValueError):
        generate_balanced_trials(0)


def test_summarize():
    """
    summarize(results) should leave wrong answers out of the averages
    """

    results = [{"condition": "congruent", "reaction_time": 0.5, "correct": True},
               {"condition": "incongruent", "reaction_time": 0.7, "correct": True},
               {"condition": "incongruent", "reaction_time": 9.0, "correct": False}]

    assert "2 of 3" in summarize(results)
    assert "Stroop effect: 200 ms" in summarize(results)
    assert "weren't enough" in summarize(results[:1])
