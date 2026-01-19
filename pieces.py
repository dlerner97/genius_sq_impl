from typing import Tuple
from utils import BoardPos, GAME_SHAPE, get_grid_init
import numpy as np
from abc import ABC
from dataclasses import dataclass

class RotationError(Exception):
    pass

class PieceBase(ABC):
    piece: np.ndarray
    piece_orig: np.ndarray
    max_rotations: int = 4
    board_pos: BoardPos = (0, 0)
    inited: bool = False

    def __init__(self) -> None:
        self.num_rotations = 0
        self.reset()
    
    def __repr__(self) -> str:
        return repr(self.board_pos) + '\n' + repr(self.piece)

    @property
    def dims(self) -> BoardPos:
        return self.piece.shape

    @property
    def lower_corner_pos(self) -> BoardPos:
        return self.board_pos[0] + self.dims[0], self.board_pos[1] + self.dims[1] 

    @property
    def grid_full_sq(self) -> Tuple[slice, slice]:
        return (
            slice(self.board_pos[0], self.lower_corner_pos[0]),
            slice(self.board_pos[1], self.lower_corner_pos[1])
        )

    @property
    def piece_grid(self) -> np.ndarray:
        grid = get_grid_init()
        grid[self.grid_full_sq] = self.piece
        return grid

    @property
    def piece_parital_sq(self) -> Tuple[np.ndarray, ...]:
        return np.where(self.piece_grid[self.grid_full_sq] == '1')

    def reset(self) -> None:
        self.board_pos = (0, 0)
        self.piece = self.piece_orig
    
    def shift(self) -> None:
        temp_pos = (self.board_pos[0] + 1, self.board_pos[1])
        if temp_pos[0] + self.dims[0] > GAME_SHAPE[0]:
            temp_pos = (0, self.board_pos[1] + 1)
            if temp_pos[1] + self.dims[1] > GAME_SHAPE[1]:
                raise IndexError("Piece out of bounds")
        self.board_pos = temp_pos
        print(self.piece_grid, '\n')

    def rotation_func(self) -> np.ndarray:
        return np.rot90(self.piece)

    def rotate(self) -> None:
        if self.num_rotations + 1 == self.max_rotations:
            raise RotationError()
        self.piece = self.rotation_func()
        self.num_rotations += 1

class LllPiece(PieceBase):
    piece_orig = np.array([
        ['1', '1'],
        ['0', '1'],
        ['0', '1']
    ])
    max_rotations = 8

    def rotation_func(self) -> np.ndarray:
        rotated = super().rotation_func()
        if self.num_rotations == 3:
            rotated = np.flip(rotated, axis=1)
        return rotated

class SqPiece(PieceBase):
    piece_orig = np.array([
        ['1', '1'],
        ['1', '1'],
    ])
    max_rotations = 0

class Str4Piece(PieceBase):
    piece_orig = np.array([
        ['1', '1', '1', '1',],
    ])
    max_rotations = 1

class Str3Piece(PieceBase):
    piece_orig = np.array([
        ['1', '1', '1'],
    ])
    max_rotations = 1

class Str2Piece(PieceBase):
    piece_orig = np.array([
        ['1', '1'],
    ])
    max_rotations = 1

class Str1Piece(PieceBase):
    piece_orig = np.array([
        ['1',],
    ])
    max_rotations = 0

class ZzzPiece(PieceBase):
    piece_orig = np.array([
        ['1', '0'],
        ['1', '1'],
        ['0', '1'],
    ])

    max_rotations = 3

    def rotation_func(self) -> np.ndarray:
        if self.num_rotations % 2 == 0:
            return super().rotation_func()
        else:
            return np.flip(self.piece, axis=1)

