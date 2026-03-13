from config import *
from datetime import date
from requests_data import *
import random

def init_schedule():
    schedule = {person: {day: "W" for day in range(1, num_days + 1)} for person in staff}
    
    for person, reqs in requests.items():
        for day in reqs.get("vacation", []):
            schedule[person][day] = "U"
    
    state = {person: {"hours_per_week": {}, "total_nights": 0} for person in staff}
    
    return schedule, state

def get_week_number(day):
    return date(year, month, day).isocalendar()[1]

def _check_hours(person, day, state):
    week = get_week_number(day)
    hours_this_week = state[person]["hours_per_week"].get(week, 0)
    return hours_this_week + 12 <= 48

def _check_slot(day, shift, schedule, weekday):
    already_assigned = sum(1 for p in staff if schedule[p][day] == shift)
    return already_assigned < required_staff[weekday][shift]

def _check_consecutive(person, day, shift, schedule):
    if shift == "D" and day > 1:
        if schedule[person][day - 1] == "N":
            return False
    
    if shift == "N":
        consecutive = 0
        for d in range(day - 1, max(0, day - 3), -1):
            if schedule[person][d] == "N":
                consecutive += 1
            else:
                break
        if consecutive >= 2:
            return False
    
    return True

def _check_constraints(person, day, shift, weekday):
    person_constraints = constraints.get(person, {})
    if shift in person_constraints.get("no_shifts", []):
        return False
    if weekday in person_constraints.get("no_weekdays", []):
        return False
    return True

def _check_requests(person, day, shift, weekday):
    person_requests = requests.get(person, {})
    if day in person_requests.get("days_off", []):
        return False
    if day in person_requests.get("vacation", []):
        return False
    no_shift_on_weekday = person_requests.get("no_shift_on_weekday", {})
    if shift in no_shift_on_weekday.get(weekday, []):
        return False
    return True

def _check_ward(day, shift):
    if day in closed_days:
        return False
    if shift == "N" and day in no_night_days:
        return False
    return True

def can_assign(person, day, shift, state, schedule):
    weekday = calendar.weekday(year, month, day)
    
    if not _check_hours(person, day, state): return False
    if schedule[person][day] != "W": return False
    if not _check_slot(day, shift, schedule, weekday): return False
    if not _check_consecutive(person, day, shift, schedule): return False
    if not _check_constraints(person, day, shift, weekday): return False
    if not _check_requests(person, day, shift, weekday): return False
    if not _check_ward(day, shift): return False
    
    return True

def assign(person, day, shift, schedule, state):
    week = get_week_number(day)
    
    schedule[person][day] = shift
    state[person]["hours_per_week"][week] = state[person]["hours_per_week"].get(week, 0) + 12
    
    if shift == "N":
        state[person]["total_nights"] += 1

def get_preferred_persons(day, shift):
    preferred = []
    for person, reqs in requests.items():
        if reqs.get("preferred_shift", {}).get(day) == shift:
            preferred.append(person)
    return preferred

def pre_assign_preferred(schedule, state):
    for day in range(1, num_days + 1):
        for shift in ("D", "N"):
            for person, reqs in requests.items():
                if reqs.get("preferred_shift", {}).get(day) == shift:
                    if can_assign(person, day, shift, state, schedule):
                        assign(person, day, shift, schedule, state)

def build_schedule(schedule, state):
    for day in range(1, num_days + 1):
        weekday = calendar.weekday(year, month, day)
        required = required_staff[weekday]

        
        for shift in ("D", "N"):
            slots = required[shift]
            
            preferred = get_preferred_persons(day, shift)
            candidates = sorted(
                staff,
                key=lambda p: (
                    0 if p in preferred else 1,
                    state[p]["total_nights"] * 2 if shift == "N" else 0,
                    sum(state[p]["hours_per_week"].values()),
                    random.random()
                )
            )
            
            assigned = 0
            for person in candidates:
                if assigned == slots:
                    break
                if can_assign(person, day, shift, state, schedule):
                    assign(person, day, shift, schedule, state)
                    assigned += 1
