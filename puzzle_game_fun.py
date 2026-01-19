from contextlib import contextmanager
from pieces import LllPiece, PieceBase, SqPiece, Str1Piece, Str2Piece, Str3Piece, Str4Piece, ZzzPiece
from typing import Callable, List, Tuple, Type
from utils import BoardPos, GAME_SHAPE, get_grid_init
import numpy as np
from abc import ABC
from dataclasses import dataclass
import random
from copy import deepcopy

OVER_SCORE = "\u203E"
BOT_RIGHT_CORNER = '_|'
BOT_LEFT_CORNER = '|_'
TOP_RIGHT_CORNER = OVER_SCORE + '|'
TOP_RIGHT_CORNER = '|' + OVER_SCORE
SEPARATOR = 'S'

@dataclass
class TempBoard():
    altered: bool
    altered_piece: PieceBase
    altered_board: np.ndarray

def init(_: PieceBase) -> None:
    pass

def shift(piece: PieceBase) -> None:
    piece.shift()

def rotate(piece: PieceBase) -> None:
    piece.rotate()

def reset(piece: PieceBase) -> None:
    piece.reset()

class Board:
    pieces: List[PieceBase] = [
        LllPiece(),
        ZzzPiece(),
        SqPiece(),
        Str4Piece(),
        Str3Piece(),
        Str2Piece(),
        Str1Piece(),
    ]


    def __init__(self) -> None:
        self.grid = get_grid_init()

    def load_seps(self, seed: int | None = None) -> None:
        random.seed(seed)
        num_seps = 0
        while num_seps < 7:
            row = random.randint(0, GAME_SHAPE[0])
            col = random.randint(0, GAME_SHAPE[1])
            if self.grid[row,col] != SEPARATOR:
                self.grid[row,col] = SEPARATOR
                num_seps += 1


    def __str__(self) -> str:
        return "\n".join(" ".join(board) for board in self.grid)
    
    def check_no_collision(self, grid: np.ndarray, piece: PieceBase) -> bool:
        print(grid[piece.piece_parital_sq])
        return bool(np.all(grid[piece.piece_parital_sq] == '0'))
    
    def check_pieces(self, grid: np.ndarray) -> None:
        pieces_check = {piece.__class__ for piece in self.pieces}
        assert len(pieces_check) == 7, f"Must have 7 independent class names {pieces_check}"
        assert np.sum(grid == SEPARATOR) == 7, "Cannot overwrite separators"

    def try_movement(self, temp_piece: PieceBase, func: Callable[[PieceBase], None]) -> TempBoard:
        temp_grid = deepcopy(self.grid)
        if temp_piece.inited:
            temp_grid[temp_piece.piece_parital_sq] = '0'
        func(temp_piece)
        changed: bool = False
        if self.check_no_collision(temp_grid, temp_piece):
            temp_grid[temp_piece.piece_parital_sq] = '1'
            temp_piece.inited = True
            changed = True

        self.check_pieces(temp_grid)
        return TempBoard(changed, temp_piece, temp_grid)

    def shift_piece(self, piece: PieceBase) -> TempBoard:
        print('shifting')
        temp_board = self.try_movement(piece, shift)
        self.print()
        input("Ready?")
        if temp_board.altered:
            return temp_board
        else:
            return self.shift_piece(temp_board.altered_piece)

    def rotate_piece(self, piece: PieceBase) -> TempBoard:
        return self.try_movement(piece, rotate)

    def init_piece(self, piece: PieceBase) -> TempBoard:
        return self.try_movement(piece, init)

    def reset_piece(self, piece: PieceBase) -> TempBoard:
        return self.try_movement(piece, reset)

    def print(self) -> None:
        print(self, '\n')

class Solver:
    def __init__(self) -> None:
        self.board = Board()
        self.board.load_seps(seed=42)
        self.board.print()

    def get_piece_order(self) -> Tuple[int, ...]:
        return tuple(range(len(self.board.pieces)))

    def place_piece(self, piece_index: int) -> None:
        piece = self.board.pieces[piece_index]
        loaded, _ = self.board.init_piece(piece)
        while not loaded:
            loaded, _ = self.board.shift_piece(piece)
            exit()


    def solve(self) -> None:
        for piece_index in self.get_piece_order():
            self.place_piece(piece_index)
            exit()


if __name__ == "__main__":
    solver = Solver()
    solver.solve()
