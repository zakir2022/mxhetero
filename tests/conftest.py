import numpy as np
import pytest

from mxhetero import build_mxene, graphene


def hexcell(a):
    return np.array([[a, 0.0], [-a / 2, a * np.sqrt(3) / 2]])


@pytest.fixture
def ti3c2o():
    return build_mxene("Ti3C2", "O")


@pytest.fixture
def gr():
    return graphene()
