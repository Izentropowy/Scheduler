from config import *
from datetime import date
from requests_data import *

def init_schedule():
    # grafik: {person: {day: "W"}}
    schedule = {person: {day: "W" for day in range(1, num_days + 1)} for person in staff}
    
    # stan pracownika: ile godzin i nocek w danym tygodniu/miesiącu
    state = {person: {"hours_per_week": {}, "total_nights": 0} for person in staff}
    
    return schedule, state

def get_week_number(day):
    return date(year, month, day).isocalendar()[1]

def can_assign(person, day, shift, state, schedule):
    week = get_week_number(day)
    hours_this_week = state[person]["hours_per_week"].get(week, 0)
    weekday = calendar.weekday(year, month, day)  # raz na górze

    if hours_this_week + 12 > 48:
        return False
    
    if schedule[person][day] != "W":
        return False
    
    if shift == "D" and day > 1:
        if schedule[person][day - 1] == "N":
            return False

    person_constraints = constraints.get(person, {})
    if shift in person_constraints.get("no_shifts", []):
        return False
    if weekday in person_constraints.get("no_weekdays", []):
        return False

    person_requests = requests.get(person, {})
    if day in person_requests.get("days_off", []):
        return False
    if day in person_requests.get("vacation", []):
        return False

    no_shift_on_weekday = person_requests.get("no_shift_on_weekday", {})
    if shift in no_shift_on_weekday.get(weekday, []):
        return False

    if day in closed_days:
        return False
    if shift == "N" and day in no_night_days:
        return False
    
    return True

def assign(person, day, shift, schedule, state):
    week = get_week_number(day)
    
    schedule[person][day] = shift
    state[person]["hours_per_week"][week] = state[person]["hours_per_week"].get(week, 0) + 12
    
    if shift == "N":
        state[person]["total_nights"] += 1

def build_schedule(schedule, state):
    for day in range(1, num_days + 1):
        weekday = calendar.weekday(year, month, day)
        required = required_staff[weekday]

        
        for shift in ("D", "N"):
            slots = required[shift]
            
            candidates = sorted(
                staff,
                key=lambda p: sum(state[p]["hours_per_week"].values())
            )
            
            assigned = 0
            for person in candidates:
                if assigned == slots:
                    break
                if can_assign(person, day, shift, state, schedule):
                    assign(person, day, shift, schedule, state)
                    assigned += 1
