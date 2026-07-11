from types.enum.Goal import Goal
from types.enum.Movement import Movement
from types.enum.Sex import Sex
from types.enum.Sweating import Sweating

WEIGHT = 0
GOAL = 1
PAL = 2
MOVEMENT = 3
SWEATING = 4
SEX = 5
SMOKING = 6
AGE = 7
LACTATING = 8


def weight(params) -> float:
    return params[WEIGHT]


def goal(params) -> Goal:
    return params[GOAL]


def pal(params) -> float:
    return params[PAL]


def movement(params) -> Movement:
    return params[MOVEMENT]


def sweating(params) -> Sweating:
    return params[SWEATING]


def sex(params) -> Sex:
    return params[SEX]


def smoking(params):
    return params[SMOKING]


def age(params):
    return params[AGE]


def lactating(params):
    return params[LACTATING]


def pregnant_and_lactating(params):
    return sex(params) == Sex.PREGNANT and lactating(params)
