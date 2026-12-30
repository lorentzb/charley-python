"""
exoplanet_hunter.py  -  find planets around other stars

Read the lab guide (PDF) first. It explains the science, the plan, and how to
approach each TODO.

HOW THIS FILE WORKS
  * Each function has a description of what goes in and what comes out.
    Your job is to replace the TODO part so the function does what it says.
  * "return None" is a placeholder. Delete it once you write your own return.
  * Work from top to bottom. Later functions use the earlier ones.
  * After each function, save and run:      python check_my_work.py
  * When everything passes, run:            python exoplanet_hunter.py
    (If "python" isn't found, use "python3" instead.)
"""

import telescope_data


# ----------------------------------------------------------------------------
# CONSTANTS  (use these names in your code instead of typing the raw numbers)
# ----------------------------------------------------------------------------

MAX_BRIGHTNESS = 50000        # the camera cannot measure anything above this
DIP_LEVEL = 0.996             # below 99.6% of normal brightness counts as a dip
MAX_GAP = 0.35                # low readings closer than this (days) are one dip
MIN_READINGS_PER_DIP = 2      # a single low reading is just a glitch
MIN_DIPS = 3                  # fewer dips than this is not enough evidence
GAP_TOLERANCE = 0.3           # how uneven (days) the dip spacing may be
DEPTH_TOLERANCE = 0.2         # how different (20%) alternating dips may be
MAX_PLANET_RADIUS = 22        # anything bigger (Earth radii) is not a planet
SUN_IN_EARTH_RADII = 109.1    # the Sun is this many times wider than Earth
DAYS_PER_YEAR = 365.25


# ============================================================================
# MISSION 1: DECODE        turn raw text into data Python can use
# ============================================================================

def is_number(text):
    """
    Decide whether a piece of text is a plain positive number.

    text:     a string, such as "10233.8" or "ERR"
    returns:  True or False

    is_number("10233.8")  -> True         is_number("ERR")    -> False
    is_number("42")       -> True         is_number("12..5")  -> False
    is_number("")         -> False        is_number("-3.1")   -> False
    """
    # TODO 1: Return True only if BOTH of these hold:
    #           - it has at least one digit and at most one "."
    #           - every character is a digit or a "."
    return None


def parse_reading(line):
    """
    Turn one raw line from the telescope into a dictionary.

    line:     a string, such as "  orb-01 | D012.5 | 10233.8 | ok "
    returns:  {"star": "ORB-01", "day": 12.5, "brightness": 10233.8, "status": "OK"}
              or None if the line is damaged
    """
    # TODO 2: a) Split the line into pieces at each "|".
    #         b) If there are not exactly 4 pieces, return None.
    #         c) Clean each piece: no extra spaces, and the star name and
    #            status in capitals.
    #         d) The day looks like "D012.5". Get rid of the "D".
    #         e) If the day or the brightness is not a number, return None.
    #            (You just wrote a function that can tell you.)
    #         f) Return the dictionary. day and brightness must be floats.
    return None


# ============================================================================
# MISSION 2: CLEAN         decide which readings can be trusted
# ============================================================================

def reject_reason(reading, days_seen):
    """
    Decide whether one reading should be thrown out, and why.

    reading:    a dictionary from parse_reading(), or None if it was damaged
    days_seen:  a set of the days we have already kept a reading for
    returns:    "damaged", "flagged", "impossible", "duplicate",
                or "" (an empty string) if the reading is good
    """
    # TODO 3: Check these in this order, and return the first that fits:
    #           "damaged"     the reading is None
    #           "flagged"     the status is anything other than "OK"
    #           "impossible"  the brightness is 0 or less, or above MAX_BRIGHTNESS
    #           "duplicate"   we already have a reading for that day
    #         If none of them fit, return "".
    #         Think about it: what would go wrong if "damaged" was checked last?
    return None


def clean_readings(lines):
    """
    Turn all the raw lines for a star into a list of trustworthy readings.

    lines:    a list of raw text lines
    returns:  two things, as a tuple:  (good, rejected)
                good      a list of reading dictionaries
                rejected  a dictionary counting each reason, such as
                          {"damaged": 3, "flagged": 9, "impossible": 7, "duplicate": 5}
    """
    good = []
    rejected = {"damaged": 0, "flagged": 0, "impossible": 0, "duplicate": 0}
    days_seen = set()

    # TODO 4: Loop over the lines. For each one:
    #           a) parse it
    #           b) find out whether there is a reason to reject it
    #           c) if there is, add 1 to that reason's count in rejected
    #           d) if not, add it to good AND remember its day in days_seen
    #         Then delete the "return None" and un-comment the line below it.
    return None
    # return good, rejected


# ============================================================================
# MISSION 3: DETECT        find the moments when the star got dimmer
# ============================================================================

def average(numbers):
    """
    Return the average of a list of numbers, or 0 if the list is empty.
    """
    # TODO 5: Add them up and divide by how many there are.
    #         Deal with the empty list first. Why would it crash otherwise?
    return None


def typical_brightness(readings):
    """
    Return the star's normal brightness: the MEDIAN of all its readings.

    The median is the middle value once the values are in order. With an even
    number of values, it is the average of the two in the middle.
    """
    # TODO 6: a) Make a list of just the brightness values.
    #         b) Put it in order.
    #         c) Return the middle value (odd length), or the average of the
    #            middle two (even length).
    return None


def find_low_readings(readings, typical, level=DIP_LEVEL):
    """
    Return a list of only the readings that are unusually dim.

    readings:  a list of reading dictionaries
    typical:   the star's normal brightness
    level:     the fraction of normal that counts as dim (0.996 means 99.6%)
    """
    # TODO 7: Keep a reading if its brightness divided by typical is below level.
    return None


def group_low_readings(low):
    """
    Collect neighboring low readings into groups. Each group is one dip.

    low:      a list of low readings, in order of day
    returns:  a list of lists

    Low readings on days 2.2, 2.3, 2.4, 6.4 and 6.5 become two groups:
    one holding days 2.2, 2.3 and 2.4, and one holding days 6.4 and 6.5.
    """
    # TODO 8: Go through the readings in order. If a reading is within MAX_GAP
    #         days of the one before it, it belongs to the current group.
    #         Otherwise it starts a new group.
    #         This is the trickiest logic in the lab. Work it out on paper
    #         first (the guide shows you how), and watch out for:
    #           - the very first reading, which has nothing before it
    #           - the very last group, which is easy to forget
    #           - an empty list, which should give back an empty list
    return None


def measure_dips(groups, typical):
    """
    Boil each group of low readings down to the facts we care about.

    groups:   a list of lists, from group_low_readings()
    typical:  the star's normal brightness
    returns:  a list of dictionaries, one per real dip, such as
              {"day": 2.3, "depth": 0.011}
                day    halfway between the group's first and last day
                depth  the fraction of light lost (0.011 means 1.1% dimmer)
    """
    # TODO 9: For each group:
    #           a) skip it if it has fewer than MIN_READINGS_PER_DIP readings
    #           b) work out the halfway day
    #           c) work out the average brightness of the group
    #           d) depth = 1 - (average brightness / typical)
    #           e) add the dictionary to your list of dips
    return None


# ============================================================================
# MISSION 4: MEASURE       turn dips into facts about the planet
# ============================================================================

def estimate_period(dips):
    """
    Return how many days the planet takes to go around its star once.
    (That is the average time from one dip to the next.)
    Returns 0 if there are fewer than 2 dips.
    """
    # Note from Sam, who worked on this before you:
    #   "This one's finished! Ran it on a few stars, no errors."
    #
    # TODO 10: Sam is right that it never crashes. It is still WRONG.
    #          Find the bug and fix it. Before touching the code, work out the
    #          answer by hand for dips on days 5, 15 and 25, then compare it
    #          with what this returns. Write what you found in NOTES.md.
    if len(dips) < 2:
        return 0
    first_day = dips[0]["day"]
    last_day = dips[-1]["day"]
    return (last_day - first_day) / len(dips)


def planet_radius(depth, star_radius):
    """
    Return the planet's radius, measured in Earth radii (Earth = 1).

    depth:        the average depth of the dips, such as 0.011
    star_radius:  the star's radius, where the Sun = 1

    Formula:  radius = star_radius x SUN_IN_EARTH_RADII x (square root of depth)
    """
    # TODO 11: Turn the formula into Python. A square root is a power of 0.5.
    return None


def orbit_distance(period, star_mass):
    """
    Return how far the planet is from its star, in AU.
    (1 AU is the distance from the Earth to the Sun.)

    period:     the length of one orbit, in days
    star_mass:  the star's mass, where the Sun = 1

    Formula (Kepler's third law):
        years    = period / DAYS_PER_YEAR
        distance = cube root of (star_mass x years squared)
    """
    # TODO 12: Turn the formula into Python. A cube root is a power of (1/3).
    #          Those parentheses matter. Try it without them and see why.
    #          Sanity check: 365.25 days around a star of mass 1 should give 1.
    return None


# ============================================================================
# MISSION 5: JUDGE         decide what the evidence really shows
# ============================================================================

def gaps_are_regular(dips):
    """
    Return True if the dips are evenly spaced, like something in a steady orbit.

    Compare every gap with the first gap. If any of them differs by more than
    GAP_TOLERANCE days, return False.
    """
    # TODO 13: a) Build a list of the gaps between each dip and the next.
    #          b) Compare each gap with the first one. A gap can be too long
    #             OR too short, so check both directions.
    #          With fewer than 2 gaps there is nothing to compare: return True.
    return None


def depths_alternate(dips):
    """
    Return True if the dips go deep, shallow, deep, shallow...

    That pattern means two stars are circling and taking turns blocking each
    other. A planet makes the same dip every time.
    """
    # TODO 14: a) With fewer than 2 dips, return False.
    #          b) Put the depths of dips 0, 2, 4... in one list, and the depths
    #             of dips 1, 3, 5... in another.
    #          c) Average each list.
    #          d) Return True if the smaller average is less than
    #             (1 - DEPTH_TOLERANCE) times the larger one.
    return None


def judge_star(dips, radius):
    """
    Give the verdict on a star.

    dips:     the list from measure_dips()
    radius:   the size of the thing causing the dips, in Earth radii
    returns:  "NO SIGNAL"          there are no dips at all
              "NOT ENOUGH DATA"    there are fewer than MIN_DIPS dips
              "NEEDS REVIEW"       the dips are not evenly spaced
              "BINARY STARS"       the depths alternate, OR the object is
                                   bigger than MAX_PLANET_RADIUS
              "PLANET CANDIDATE"   it survived every test
    """
    # TODO 15: Turn that list into an if / elif / else chain, in that order.
    return None


def planet_type(radius):
    """
    Name the kind of planet, going by its radius in Earth radii.

        below 1.25         "Earth-size"
        1.25 up to 2       "Super-Earth"
        2 up to 6          "Neptune-size"
        6 and above        "Gas giant"

    A radius exactly on a boundary goes in the bigger group (2.0 is
    "Neptune-size").
    """
    # TODO 16: Another if / elif / else chain.
    return None


# ============================================================================
# MISSION 6: REPORT        connect every piece into one working program
# ============================================================================

def analyze_star(name, star):
    """
    Run the whole investigation on one star.

    name:     the star's name, such as "ORB-01"
    star:     that star's dictionary from telescope_data.STARS, with the keys
              "radius", "mass", "luminosity" and "readings"
    returns:  a dictionary with exactly these keys:
                "star"      the name
                "kept"      how many readings were good
                "rejected"  the dictionary of rejection counts
                "dips"      how many dips were found
                "period"    days per orbit
                "radius"    the object's radius in Earth radii
                "distance"  its distance from the star in AU
                "verdict"   the answer from judge_star()
                "type"      the answer from planet_type() if the verdict is
                            "PLANET CANDIDATE", otherwise ""
    """
    # TODO 17: You have already written every piece. Now call them in the right
    #          order, storing each answer in a variable for the next step:
    #            raw lines -> good readings -> typical brightness
    #            -> low readings -> groups -> dips -> period, radius, distance
    #            -> verdict -> type
    #          For the radius, use the average depth of all the dips.
    #          clean_readings() returns two things. You can catch both at once:
    #              good, rejected = clean_readings(...)
    return None


def rank_candidates(results):
    """
    List the planet candidates from smallest to largest.

    results:  a list of dictionaries from analyze_star()
    returns:  a list of star names, using only the "PLANET CANDIDATE" ones
    """
    # TODO 18: Python can't sort dictionaries directly, but it can sort tuples,
    #          and it compares their first item first. So:
    #            a) build a list of (radius, name) tuples for the candidates
    #            b) sort it
    #            c) build and return a list of just the names
    return None


# ============================================================================
# FINAL MISSION: THE MYSTERY STAR
# ============================================================================

def investigate_mystery_star():
    """
    ORB-08 comes back as "NEEDS REVIEW". Your program has noticed something it
    doesn't understand. Work out what is really going on.
    """
    # TODO 19: There are no steps this time. That's the point.
    #          Start by printing the day and depth of every dip on ORB-08 and
    #          looking for a pattern. Once you have an idea, write code that
    #          tests it, using the functions you already have.
    #          Write your conclusion, and your evidence, in NOTES.md.
    print("The mystery star has not been investigated yet.")


# ============================================================================
# PROVIDED CODE            already finished, so you don't need to change it
# ============================================================================

def draw_light_curve(name, columns=80, rows=14):
    """
    Draw a star's brightness over time using text characters.
    Works as soon as Missions 1 and 2 are done.
    Example:  draw_light_curve("ORB-01")
    """
    cleaned = clean_readings(telescope_data.STARS[name]["readings"])
    if cleaned is None:
        print("Finish Missions 1 and 2 before drawing a light curve.")
        return
    good = cleaned[0]
    last_day = good[-1]["day"]

    # Each column covers a slice of time and shows the dimmest reading in it.
    dimmest = [None] * columns
    for reading in good:
        column = int(reading["day"] / (last_day + 0.001) * columns)
        if dimmest[column] is None or reading["brightness"] < dimmest[column]:
            dimmest[column] = reading["brightness"]

    values = [value for value in dimmest if value is not None]
    top = max(values)
    step = (top - min(values)) / (rows - 1)

    print()
    print(name + ": brightness over time (each * is the dimmest reading in its slice)")
    for row in range(rows):
        line = ""
        for value in dimmest:
            if value is not None and round((top - value) / step) == row:
                line += "*"
            else:
                line += " "
        print(str(round(top - row * step)).rjust(7) + " |" + line)
    print("        +" + "-" * columns)
    print("         day 0" + ("day " + str(round(last_day))).rjust(columns - 5))
    print()


def print_report(results):
    """Print a neat table with one row per star."""
    print()
    print("ORB SURVEY RESULTS")
    print("=" * 86)
    print("STAR     KEPT  THROWN OUT  DIPS  VERDICT           PERIOD   RADIUS   DISTANCE  TYPE")
    print("                                                   (days)  (Earth=1)   (AU)")
    print("-" * 86)
    for r in results:
        thrown_out = sum(r["rejected"].values())
        line = r["star"].ljust(9) + str(r["kept"]).rjust(4) + str(thrown_out).rjust(12)
        line += str(r["dips"]).rjust(6) + "  " + r["verdict"].ljust(17)
        if r["verdict"] == "PLANET CANDIDATE":
            line += ("%.2f" % r["period"]).rjust(7) + ("%.2f" % r["radius"]).rjust(10)
            line += ("%.3f" % r["distance"]).rjust(9) + "   " + r["type"]
        print(line)
    print("=" * 86)


def main():
    """The program starts here."""
    # Remove the # from the next line to see a star's light curve.
    # draw_light_curve("ORB-01")

    results = []
    for name in telescope_data.STARS:
        result = analyze_star(name, telescope_data.STARS[name])
        if result is None:
            print("analyze_star() isn't finished yet, so there is no report to print.")
            print("Run check_my_work.py to see what to do next.")
            return
        results.append(result)

    print_report(results)

    ranking = rank_candidates(results)
    if ranking is not None:
        print("Candidates, smallest first:", ", ".join(ranking))
    print()
    investigate_mystery_star()


# This runs main() when you run this file, but not when check_my_work.py
# imports it.
if __name__ == "__main__":
    main()
