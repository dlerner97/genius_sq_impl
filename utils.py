from typing import Tuple

import numpy as np


GAME_SHAPE = (6,6)
BoardPos = Tuple[int, ...]

def get_grid_init() -> np.ndarray:
    grid = np.zeros(GAME_SHAPE, dtype=str)
    grid[:,:] = 0
    return grid