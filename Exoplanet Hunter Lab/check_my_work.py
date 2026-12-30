"""
check_my_work.py  -  test your functions as you write them

Run it after every function:    python check_my_work.py

It shows a checklist, then explains the first thing that needs attention.
Real programmers call these "unit tests": small examples with known answers.
You don't need to edit this file. (The answers for the real stars are at the
bottom, so stop scrolling if you don't want spoilers!)
"""

import copy
import pprint
import traceback

import exoplanet_hunter as lab
import telescope_data


def reading(day, brightness, status="OK"):
    """Build a reading dictionary for a test."""
    return {"star": "TEST", "day": day, "brightness": brightness, "status": status}


def dips(days, depths):
    """Build a list of dips for a test."""
    result = []
    for i in range(len(days)):
        result.append({"day": days[i], "depth": depths[i]})
    return result


def same(a, b):
    """Compare two answers, allowing tiny rounding differences in decimals."""
    if a is None or b is None:
        return a is b
    if isinstance(b, bool) or isinstance(a, bool):
        return a is b
    if isinstance(b, (int, float)) and isinstance(a, (int, float)):
        return abs(a - b) < 0.000001
    if type(a) != type(b):
        return False
    if isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in b)
    return a == b


A, B, C = reading(2.2, 99.0), reading(2.3, 98.0), reading(2.4, 99.0)
D, E = reading(6.4, 98.0), reading(6.5, 98.0)
GOOD_LINE = {"star": "ORB-01", "day": 12.5, "brightness": 10233.8, "status": "OK"}
STEADY = dips([5, 15, 25], [0.01, 0.01, 0.01])

# Each entry: (mission, TODO number, function name, [(inputs, right answer), ...])
TESTS = [
    (1, 1, "is_number", [
        (("10233.8",), True), (("42",), True), (("ERR",), False), (("",), False),
        (("12..5",), False), (("98#1.2",), False), (("-3.1",), False), ((".",), False)]),
    (1, 2, "parse_reading", [
        (("ORB-01 | D012.5 | 10233.8 | OK",), GOOD_LINE),
        (("   orb-01 | D012.5 | 10233.8 | ok  ",), GOOD_LINE),
        (("ORB-01 | D012.5",), None), (("@@ SIGNAL LOST @@",), None),
        (("ORB-01 | D012.5 | ERR | OK",), None), (("ORB-01 | D0?.? | 10233.8 | OK",), None)]),
    (2, 3, "reject_reason", [
        ((reading(1.0, 500.0), set()), ""), ((None, set()), "damaged"),
        ((reading(1.0, 500.0, "BAD"), set()), "flagged"),
        ((reading(1.0, 0.0), set()), "impossible"),
        ((reading(1.0, 99999.9), set()), "impossible"),
        ((reading(1.0, 50000), set()), ""),
        ((reading(1.0, 500.0), {0.9, 1.0}), "duplicate"),
        ((reading(1.0, 0.0, "BAD"), {1.0}), "flagged")]),
    (2, 4, "clean_readings", [
        ((["test | D001.0 | 500.0 | OK", "TEST | D001.0 | 500.0 | OK", "TEST | D001.1 | ERR | OK",
           "TEST | D001.2 | 500.0 | BAD", "TEST | D001.2 | 501.0 | OK", "TEST | D001.3 | 0.0 | OK"],),
         ([reading(1.0, 500.0), reading(1.2, 501.0)],
          {"damaged": 1, "flagged": 1, "impossible": 1, "duplicate": 1}))]),
    (3, 5, "average", [(([2, 4, 9],), 5), (([7],), 7), (([],), 0)]),
    (3, 6, "typical_brightness", [
        (([reading(1, 30.0), reading(2, 10.0), reading(3, 20.0)],), 20),
        (([reading(1, 40.0), reading(2, 10.0), reading(3, 20.0), reading(4, 30.0)],), 25)]),
    (3, 7, "find_low_readings", [
        (([reading(1, 100.0), B, reading(3, 99.7)], 100), [B]),
        (([reading(1, 100.0), B, reading(3, 99.7)], 100, 0.9), []),
        (([reading(1, 200.0), reading(2, 198.0)], 200), [reading(2, 198.0)])]),
    (3, 8, "group_low_readings", [
        (([A, B, C, D, E],), [[A, B, C], [D, E]]), (([A, C],), [[A, C]]),
        (([A, D],), [[A], [D]]), (([A],), [[A]]), (([],), [])]),
    (3, 9, "measure_dips", [
        (([[A, B, C], [D, E]], 100), dips([2.3, 6.45], [1 - 296 / 300, 0.02])),
        (([[A], [D, E]], 100), dips([6.45], [0.02])), (([], 100), [])]),
    (4, 10, "estimate_period", [
        ((STEADY,), 10), ((dips([2, 6], [0.01, 0.01]),), 4), ((dips([3], [0.01]),), 0)]),
    (4, 11, "planet_radius", [((0.01, 1.0), 10.91), ((0.04, 0.5), 10.91), ((0, 1.0), 0)]),
    (4, 12, "orbit_distance", [((365.25, 1.0), 1), ((365.25 * 8, 1.0), 4), ((365.25, 8.0), 2)]),
    (5, 13, "gaps_are_regular", [
        ((STEADY,), True), ((dips([5, 15, 25.1], [0.01] * 3),), True),
        ((dips([5, 15, 30], [0.01] * 3),), False), ((dips([5, 15, 20], [0.01] * 3),), False),
        ((dips([5, 15], [0.01] * 2),), True), (([],), True)]),
    (5, 14, "depths_alternate", [
        ((dips([1, 2, 3, 4], [0.06, 0.03, 0.06, 0.03]),), True),
        ((dips([1, 2, 3, 4], [0.03, 0.06, 0.03, 0.06]),), True),
        ((dips([1, 2, 3, 4], [0.010, 0.011, 0.010, 0.011]),), False), (([],), False)]),
    (5, 15, "judge_star", [
        (([], 0), "NO SIGNAL"), ((dips([5, 15], [0.01] * 2), 11), "NOT ENOUGH DATA"),
        ((dips([5, 15, 20], [0.01] * 3), 11), "NEEDS REVIEW"),
        ((dips([5, 15, 25], [0.06, 0.03, 0.06]), 11), "BINARY STARS"),
        ((STEADY, 30), "BINARY STARS"), ((STEADY, 11), "PLANET CANDIDATE")]),
    (5, 16, "planet_type", [
        ((1.0,), "Earth-size"), ((1.25,), "Super-Earth"), ((1.9,), "Super-Earth"),
        ((2.0,), "Neptune-size"), ((5.9,), "Neptune-size"), ((6,), "Gas giant"), ((11,), "Gas giant")]),
    (6, 17, "analyze_star", []),      # tested on the real stars, see below
    (6, 18, "rank_candidates", [
        (([{"star": "BIG", "radius": 11, "verdict": "PLANET CANDIDATE"},
           {"star": "FAKE", "radius": 5, "verdict": "BINARY STARS"},
           {"star": "SMALL", "radius": 2, "verdict": "PLANET CANDIDATE"}],), ["SMALL", "BIG"]),
        (([],), [])]),
]


def show(value):
    """Turn a value into text, spreading long ones over several lines."""
    text = repr(value)
    if len(text) <= 60:
        return text
    lines = pprint.pformat(value, width=84, sort_dicts=False).split("\n")
    return "\n        " + "\n        ".join(lines)


def explain_crash(error):
    """Describe a crash, pointing at the line in exoplanet_hunter.py."""
    message = "It crashed with  " + type(error).__name__ + ": " + str(error)
    for step in reversed(traceback.extract_tb(error.__traceback__)):
        if step.filename.endswith("exoplanet_hunter.py"):
            message += "\n      on line " + str(step.lineno) + ":  " + step.line
            break
    return message


def check_function(name, examples):
    """Return (status, explanation) for one function."""
    problem = ""
    only_none = True
    for inputs, right in examples:
        call = name + "(" + ", ".join(show(x) for x in inputs) + ")"
        try:
            answer = getattr(lab, name)(*copy.deepcopy(inputs))
        except Exception as error:
            return "FIX", "You ran:   " + call + "\n      " + explain_crash(error)
        if answer is not None:
            only_none = False
        if problem == "" and not same(answer, right):
            problem = ("You ran:   " + call + "\n      Expected:  " + show(right)
                       + "\n      Got:       " + show(answer))
            if answer is None:
                problem += "\n      (None usually means a missing return.)"
    if problem == "":
        return "PASS", ""
    if only_none:
        return "TO DO", ("It returned None every time, so it probably isn't written yet."
                         "\n      If you have written it, start with this example:\n      " + problem)
    return "FIX", problem


def check_real_stars():
    """Run analyze_star() on the real data and compare it with the answers."""
    keys = {"star", "kept", "rejected", "dips", "period", "radius", "distance", "verdict", "type"}
    for name in telescope_data.STARS:
        try:
            result = lab.analyze_star(name, copy.deepcopy(telescope_data.STARS[name]))
        except Exception as error:
            return "FIX", "Star " + name + ". " + explain_crash(error)
        if result is None:
            return "TO DO", "Not written yet. This is your next job!"
        if not isinstance(result, dict) or set(result.keys()) != keys:
            return "FIX", "It should return a dictionary with exactly these keys:\n      " + ", ".join(sorted(keys))
        right = dict(zip(ANSWER_KEYS, ANSWERS[name]))
        right["star"] = name
        for key in ["star"] + ANSWER_KEYS:
            answer = result[key]
            if isinstance(right[key], float) and isinstance(answer, (int, float)):
                matches = abs(answer - right[key]) < 0.002
            else:
                matches = same(answer, right[key])
            if not matches:
                return "FIX", ('For star ' + name + ', the "' + key + '" value is not right.\n      You got: '
                               + repr(answer) + "\n      Print each step for this star and see where it goes wrong.")
    return "PASS", ""


def main():
    print()
    print("CHECKING YOUR WORK")
    first_problem = None
    passed = 0
    last_mission = 0
    for mission, number, name, examples in TESTS:
        if mission != last_mission:
            print("\n  Mission", mission)
            last_mission = mission
        if name == "analyze_star":
            status, explanation = check_real_stars()
        else:
            status, explanation = check_function(name, examples)
        print("    [" + status.center(5) + "]  TODO " + str(number).rjust(2) + "  " + name)
        if status == "PASS":
            passed += 1
        elif first_problem is None:
            first_problem = (number, name, explanation)

    print("\n  " + str(passed) + " of " + str(len(TESTS)) + " done.")
    if first_problem is None:
        print("  Everything passes! Run exoplanet_hunter.py to see your survey,")
        print("  then take on the mystery star (TODO 19). No test can check that one.")
    else:
        number, name, explanation = first_problem
        print("\n  NEXT UP: TODO " + str(number) + ", " + name + "()")
        print("      " + explanation)
    print()


# ---------------------------- SPOILERS BELOW ----------------------------------











ANSWER_KEYS = ["kept", "rejected", "dips", "period", "radius", "distance", "verdict", "type"]
ANSWERS = {
    "ORB-01": [386, {'damaged': 5, 'flagged': 5, 'impossible': 4, 'duplicate': 7}, 9, 4.2000, 11.4973,
               0.0509, 'PLANET CANDIDATE', 'Gas giant'],
    "ORB-02": [373, {'damaged': 10, 'flagged': 7, 'impossible': 10, 'duplicate': 8}, 0, 0.0000, 0.0000,
               0.0000, 'NO SIGNAL', ''],
    "ORB-03": [379, {'damaged': 6, 'flagged': 11, 'impossible': 4, 'duplicate': 5}, 8, 5.1000, 26.1415,
               0.0595, 'BINARY STARS', ''],
    "ORB-04": [372, {'damaged': 11, 'flagged': 8, 'impossible': 9, 'duplicate': 6}, 3, 14.6000, 1.8622,
               0.0684, 'PLANET CANDIDATE', 'Super-Earth'],
    "ORB-05": [382, {'damaged': 1, 'flagged': 6, 'impossible': 11, 'duplicate': 4}, 4, 9.3000, 5.2243,
               0.0730, 'PLANET CANDIDATE', 'Neptune-size'],
    "ORB-06": [373, {'damaged': 10, 'flagged': 10, 'impossible': 7, 'duplicate': 5}, 2, 23.0000, 9.9885,
               0.1609, 'NOT ENOUGH DATA', ''],
    "ORB-07": [371, {'damaged': 12, 'flagged': 11, 'impossible': 6, 'duplicate': 13}, 6, 6.4000, 29.2599,
               0.0707, 'BINARY STARS', ''],
    "ORB-08": [377, {'damaged': 14, 'flagged': 6, 'impossible': 3, 'duplicate': 7}, 9, 4.5625, 9.4139,
               0.0478, 'NEEDS REVIEW', ''],
}


if __name__ == "__main__":
    main()
