from collections import namedtuple
import random

# ---------------------------------------------------------------------------
# โครงสร้าง State ของเกม (สไตล์ AIMA)
# ---------------------------------------------------------------------------
GameState = namedtuple('GameState', ['to_move', 'utility', 'board', 'moves', 'terminal'])

infinity = float('inf')


# ---------------------------------------------------------------------------
# Base class ของเกม (แบบง่าย ๆ ให้ Hexapawn สืบทอด)
# ---------------------------------------------------------------------------
class Game:
   

    def actions(self, state):
        raise NotImplementedError

    def result(self, state, move):
        raise NotImplementedError

    def utility(self, state, player):
        raise NotImplementedError

    def terminal_test(self, state):
        return not self.actions(state)

    def to_move(self, state):
        return state.to_move

    def display(self, state):
        print(state)


# ---------------------------------------------------------------------------
# Hexapawn Game
# ---------------------------------------------------------------------------
class HexapawnGame(Game):
    def __init__(self, h=3, w=3):
        self.h = h
        self.w = w
        board = {}
        for c in range(w):
            board[(c, h - 1)] = 'W'
            board[(c, 0)] = 'B'
        moves = self.compute_moves(board, 'W')
        self.initial = GameState(to_move='W', utility=0, board=board, moves=moves, terminal=False)

    def compute_moves(self, board, player):
        moves = []
        direction = -1 if player == 'W' else 1
        opponent = 'B' if player == 'W' else 'W'
        for (c, r), val in board.items():
            if val != player:
                continue
            nr = r + direction
            if not (0 <= nr < self.h):
                continue
            # เดินตรงไปข้างหน้า (ต้องว่าง)
            if (c, nr) not in board:
                moves.append(((c, r), (c, nr)))
            # กินเฉียงซ้าย/ขวา
            for dc in (-1, 1):
                nc = c + dc
                if 0 <= nc < self.w and board.get((nc, nr)) == opponent:
                    moves.append(((c, r), (nc, nr)))
        return moves

    def actions(self, state):
        return state.moves

    def result(self, state, move):
        (fc, fr), (tc, tr) = move
        player = state.to_move
        board = dict(state.board)
        del board[(fc, fr)]
        board[(tc, tr)] = player  # ถ้ามีเบี้ยฝ่ายตรงข้ามอยู่ที่ (tc,tr) จะถูกทับ = โดนกิน

        opponent = 'B' if player == 'W' else 'W'
        next_moves = self.compute_moves(board, opponent)
        terminal, util = self.compute_outcome(board, move, player, next_moves)

        return GameState(to_move=opponent, utility=util, board=board,
                          moves=next_moves, terminal=terminal)

    def compute_outcome(self, board, move, player, next_moves):
        (fc, fr), (tc, tr) = move
        opponent = 'B' if player == 'W' else 'W'

        # 1) เดินถึงแถวบ้านของฝ่ายตรงข้าม (สุดกระดาน) = ชนะจริง
        if player == 'W' and tr == 0:
            return True, 1
        if player == 'B' and tr == self.h - 1:
            return True, -1

        # 2) กินเบี้ยฝ่ายตรงข้ามจนหมด แต่ไม่มีใครถึงอีกฝั่ง = เสมอ
        if not any(v == opponent for v in board.values()):
            return True, 0

        # 3) ฝ่ายตรงข้าม (คนที่จะเดินตาถัดไป) ไม่มีตาเดินให้เดิน (ตัน) แต่ไม่มีใครถึงอีกฝั่ง = เสมอ
        if not next_moves:
            return True, 0

        # ยังไม่จบเกม
        return False, 0

    def utility(self, state, player):
        return state.utility if player == 'W' else -state.utility

    def terminal_test(self, state):
        return state.terminal

    def display(self, state):
        board = state.board
        print('   ' + ' '.join(str(c) for c in range(self.w)))
        for r in range(self.h):
            row = ' '.join(board.get((c, r), '.') for c in range(self.w))
            print(f'{r}: {row}')
        print()


# ---------------------------------------------------------------------------
# Alpha-Beta Pruning Search (สไตล์ AIMA)
# ---------------------------------------------------------------------------
def alpha_beta_search(state, game):
    player = game.to_move(state)

    def max_value(state, alpha, beta):
        if game.terminal_test(state):
            return game.utility(state, player)
        v = -infinity
        for a in game.actions(state):
            v = max(v, min_value(game.result(state, a), alpha, beta))
            if v >= beta:
                return v
            alpha = max(alpha, v)
        return v

    def min_value(state, alpha, beta):
        if game.terminal_test(state):
            return game.utility(state, player)
        v = infinity
        for a in game.actions(state):
            v = min(v, max_value(game.result(state, a), alpha, beta))
            if v <= alpha:
                return v
            beta = min(beta, v)
        return v

    best_score = -infinity
    beta = infinity
    best_action = None
    for a in game.actions(state):
        v = min_value(game.result(state, a), best_score, beta)
        if v > best_score:
            best_score = v
            best_action = a
    return best_action


# ---------------------------------------------------------------------------
# Players
# ---------------------------------------------------------------------------
def alpha_beta_player(game, state):
    return alpha_beta_search(state, game)


def random_player(game, state):
    return random.choice(game.actions(state))


def query_player(game, state):
    game.display(state)
    print('ตาเดินที่เดินได้:')
    moves = game.actions(state)
    for i, m in enumerate(moves):
        print(f'  [{i}] {m[0]} -> {m[1]}')
    idx = int(input('เลือกหมายเลขตาเดิน: '))
    return moves[idx]


# ---------------------------------------------------------------------------
# ฟังก์ชันรันเกม
# ---------------------------------------------------------------------------
def play_game(game, *players, verbose=True):
    state = game.initial
    player_fn = {'W': players[0], 'B': players[1]}

    while True:
        if verbose:
            game.display(state)
        if game.terminal_test(state):
            if verbose:
                if state.utility == 1:
                    print('ผลลัพธ์: White (W) ชนะ!')
                elif state.utility == -1:
                    print('ผลลัพธ์: Black (B) ชนะ!')
                else:
                    print('เสมอ')
            return state.utility

        current = game.to_move(state)
        move = player_fn[current](game, state)
        state = game.result(state, move)


# ---------------------------------------------------------------------------
# Demo
# ---------------------------------------------------------------------------
def main():
    print('=== Hexapawn: คุณ (White) vs Alpha-Beta AI (Black) ===')
    print('กติกา: ชนะจริงต้องเดินเบี้ยไปถึงแถวสุดท้ายของอีกฝั่งเท่านั้น')
    print('ถ้าเกมจบด้วยเหตุผลอื่น (กินหมด/อีกฝ่ายตัน) โดยไม่มีใครถึงอีกฝั่ง = เสมอ\n')
    game = HexapawnGame(h=3, w=3)
    play_game(game, query_player, alpha_beta_player)


if __name__ == '__main__':
    main()