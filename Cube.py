import random
from ursina import *

app = Ursina()

move_queue = []
move_timer = 0
is_playing = False

faceU = ['Y', 'Y', 'Y', 'Y', 'Y', 'Y', 'Y', 'Y', 'Y']  # Top
faceD = ['W', 'W', 'W', 'W', 'W', 'W', 'W', 'W', 'W']  # Bottom
faceF = ['G', 'G', 'G', 'G', 'G', 'G', 'G', 'G', 'G']  # Front
faceB = ['B', 'B', 'B', 'B', 'B', 'B', 'B', 'B', 'B']  # Back
faceL = ['R', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R']  # Left
faceR = ['O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'O']  # Right

#+-------------+
#                    |  0   1   2  |
#                    |  3  [U]  5  |  <-- faceU (Top - Yellow)
#                    |  6   7   8  |
#      +-------------+-------------+-------------+-------------+
#      |  0   1   2  |  0   1   2  |  0   1   2  |  0   1   2  |
#      |  3  [L]  5  |  3  [F]  5  |  3  [R]  5  |  3  [B]  5  |
#      |  6   7   8  |  6   7   8  |  6   7   8  |  6   7   8  |
#      +-------------+-------------+-------------+-------------+
#                    |  0   1   2  |
#                    |  3  [D]  5  |  <-- faceD (Bottom - White)
#                    |  6   7   8  |
#                    +-------------+


# 012
# 345
# 678

# This will be the cube face, with the numbers referring to the index of the sticker you want, so top left sticker would be accessed by index 1 etc


def U():
    faceU[0], faceU[1], faceU[2], faceU[3], faceU[5], faceU[6], faceU[7], faceU[8] = (
        faceU[6], faceU[3], faceU[0], faceU[7], faceU[1], faceU[8], faceU[5], faceU[2]
    )
    faceF[0], faceF[1], faceF[2], faceL[0], faceL[1], faceL[2], faceB[0], faceB[1], faceB[2], faceR[0], faceR[1], faceR[2] = (
        faceR[0], faceR[1], faceR[2], faceF[0], faceF[1], faceF[2], faceL[0], faceL[1], faceL[2], faceB[0], faceB[1], faceB[2]
    )

def D():
    faceD[0], faceD[1], faceD[2], faceD[3], faceD[5], faceD[6], faceD[7], faceD[8] = (
        faceD[6], faceD[3], faceD[0], faceD[7], faceD[1], faceD[8], faceD[5], faceD[2]
    )
    faceF[6], faceF[7], faceF[8], faceR[6], faceR[7], faceR[8], faceB[6], faceB[7], faceB[8], faceL[6], faceL[7], faceL[8] = (
        faceL[6], faceL[7], faceL[8], faceF[6], faceF[7], faceF[8], faceR[6], faceR[7], faceR[8], faceB[6], faceB[7], faceB[8]
    )

def F():
    faceF[0], faceF[1], faceF[2], faceF[3], faceF[5], faceF[6], faceF[7], faceF[8] = (
        faceF[6], faceF[3], faceF[0], faceF[7], faceF[1], faceF[8], faceF[5], faceF[2]
    )
    faceU[6], faceU[7], faceU[8], faceR[0], faceR[3], faceR[6], faceD[2], faceD[1], faceD[0], faceL[8], faceL[5], faceL[2] = (
        faceL[8], faceL[5], faceL[2], faceU[6], faceU[7], faceU[8], faceR[0], faceR[3], faceR[6], faceD[2], faceD[1], faceD[0]
    )

def B():
    faceB[0], faceB[1], faceB[2], faceB[3], faceB[5], faceB[6], faceB[7], faceB[8] = (
        faceB[6], faceB[3], faceB[0], faceB[7], faceB[1], faceB[8], faceB[5], faceB[2]
    )
    faceU[2], faceU[1], faceU[0], faceL[0], faceL[3], faceL[6], faceD[6], faceD[7], faceD[8], faceR[8], faceR[5], faceR[2] = (
        faceR[8], faceR[5], faceR[2], faceU[2], faceU[1], faceU[0], faceL[0], faceL[3], faceL[6], faceD[6], faceD[7], faceD[8]
    )

def L():
    faceL[0], faceL[1], faceL[2], faceL[3], faceL[5], faceL[6], faceL[7], faceL[8] = (
        faceL[6], faceL[3], faceL[0], faceL[7], faceL[1], faceL[8], faceL[5], faceL[2]
    )
    faceU[0], faceU[3], faceU[6], faceF[0], faceF[3], faceF[6], faceD[0], faceD[3], faceD[6], faceB[8], faceB[5], faceB[2] = (
        faceB[8], faceB[5], faceB[2], faceU[0], faceU[3], faceU[6], faceF[0], faceF[3], faceF[6], faceD[0], faceD[3], faceD[6]
    )

def R():
    faceR[0], faceR[1], faceR[2], faceR[3], faceR[5], faceR[6], faceR[7], faceR[8] = (
        faceR[6], faceR[3], faceR[0], faceR[7], faceR[1], faceR[8], faceR[5], faceR[2]
    )
    faceU[8], faceU[5], faceU[2], faceB[0], faceB[3], faceB[6], faceD[8], faceD[5], faceD[2], faceF[8], faceF[5], faceF[2] = (
        faceF[8], faceF[5], faceF[2], faceU[8], faceU[5], faceU[2], faceB[0], faceB[3], faceB[6], faceD[8], faceD[5], faceD[2]
    )

def M():
    faceU[1], faceU[4], faceU[7], faceB[7], faceB[4], faceB[1], faceD[1], faceD[4], faceD[7], faceF[1], faceF[4], faceF[7] = (
        faceF[1], faceF[4], faceF[7], faceU[1], faceU[4], faceU[7], faceB[7], faceB[4], faceB[1], faceD[1], faceD[4], faceD[7]
    )

def E():
    faceF[3], faceF[4], faceF[5], faceR[3], faceR[4], faceR[5], faceB[3], faceB[4], faceB[5], faceL[3], faceL[4], faceL[5] = (
        faceL[3], faceL[4], faceL[5], faceF[3], faceF[4], faceF[5], faceR[3], faceR[4], faceR[5], faceB[3], faceB[4], faceB[5]
    )

def S():
    faceU[3], faceU[4], faceU[5], faceR[1], faceR[4], faceR[7], faceD[5], faceD[4], faceD[3], faceL[7], faceL[4], faceL[1] = (
        faceL[7], faceL[4], faceL[1], faceU[3], faceU[4], faceU[5], faceR[1], faceR[4], faceR[7], faceD[5], faceD[4], faceD[3]
    )

def x():  # Rotate whole cube like R
    R()
    M()
    for _ in range(3):
        L()

def y():  # Rotate whole cube like U
    U()
    for _ in range(3):
        E()
        D()

def z():  # Rotate whole cube like F
    F()
    S()
    for _ in range(3):
        B()

def run_single_move(move):
    times = 3 if "'" in move else (2 if "2" in move else 1)
    for _ in range(times):
        if move[0] == 'U':
            U()
        elif move[0] == 'D':
            D()
        elif move[0] == 'F':
            F()
        elif move[0] == 'B':
            B()
        elif move[0] == 'L':
            L()
        elif move[0] == 'R':
            R()
        elif move[0] == 'M':
            M()
        elif move[0] == 'E':
            E()
        elif move[0] == 'S':
            S()
        elif move[0] == 'x':
            x()
        elif move[0] == 'y':
            y()
        elif move[0] == 'z':
            z()
    update_3d()

def alg(algorithm):
    for move in algorithm.split():
        if not is_playing:
            move_queue.append(move)
        run_single_move(move)

def play_solution(solve_function):
    global is_playing, move_queue
    move_queue = []
    snap = (faceU[:], faceD[:], faceF[:], faceB[:], faceL[:], faceR[:])
    solve_function()
    faceU[:], faceD[:], faceF[:], faceB[:], faceL[:], faceR[:] = snap
    update_3d()
    is_playing = True

def update():
    global move_timer, is_playing
    if is_playing and move_queue:
        move_timer += time.dt
        if move_timer >= 0.25:
            move_timer = 0
            next_move = move_queue.pop(0)
            run_single_move(next_move)
            if not move_queue:
                is_playing = False

def get_color(letter):
    if letter == 'W': return color.white
    if letter == 'Y': return color.yellow
    if letter == 'G': return color.green
    if letter == 'B': return color.blue
    if letter == 'R': return color.red
    if letter == 'O': return color.orange

def build_face_3d(pos, rot):
    parent = Entity(position=pos, rotation=rot)
    squares = []
    for i in range(9):
        row = 1 - (i // 3)
        col = (i % 3) - 1
        sq = Entity(parent=parent, model='quad', position=(col, row, -0.01), scale=0.92)
        squares.append(sq)
    return squares

Entity(model='cube', color=color.black, scale=2.95)
F_3d = build_face_3d((0, 0, -1.5), (0, 0, 0))
B_3d = build_face_3d((0, 0,  1.5), (0, 180, 0))
U_3d = build_face_3d((0,  1.5, 0), (90, 0, 0))
D_3d = build_face_3d((0, -1.5, 0), (-90, 0, 0))
L_3d = build_face_3d((-1.5, 0, 0), (0, 90, 0))
R_3d = build_face_3d(( 1.5, 0, 0), (0, -90, 0))

def update_3d():
    for i in range(9):
        U_3d[i].color = get_color(faceU[i])
        D_3d[i].color = get_color(faceD[i])
        F_3d[i].color = get_color(faceF[i])
        B_3d[i].color = get_color(faceB[i])
        L_3d[i].color = get_color(faceL[i])
        R_3d[i].color = get_color(faceR[i])

def input(key):
    suffix = "'" if held_keys['shift'] else ""
    if key in ['u', 'd', 'f', 'b', 'l', 'r']:
        alg(key.upper() + suffix)
    elif key in ['x', 'y', 'z']:
        alg(key + suffix)

def sexy_move():
    alg("R U R' U'")

def scramble():
    moves = ['U', "U'", 'U2', 'D', "D'", 'D2', 'F', "F'", 'F2', 'B', "B'", 'B2', 'L', "L'", 'L2', 'R', "R'", 'R2']
    seq = " ".join(random.choices(moves, k=20))
    print("Scramble:", seq)
    alg(seq)


def checkSolved():
    if (faceF[1] == faceF[4] and faceR[1] == faceR[4] and faceL[1] == faceL[4] and faceB[1] == faceB[4] and faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4]):
        return True


def make_daisy():
    while not (faceU[1] == 'W' and faceU[3] == 'W' and faceU[5] == 'W' and faceU[7] == 'W'):
        for i in range(0,4):
            if faceU[1] == 'W' and faceU[3] == 'W' and faceU[5] == 'W' and faceU[7] == 'W':
                break
            if faceF[1] == 'W':
                while faceU[5] == 'W':
                    alg("U")
                alg("F R")
            elif faceF[5] == 'W':
                while faceU[5] == 'W':
                    alg("U")
                alg("R")
            elif faceF[7] == 'W':
                while faceU[5] == 'W':
                    alg("U")
                alg("F' R")
            elif faceF[3] == 'W':
                while faceU[5] == 'W':
                    alg("U")
                alg("F2 R")
            elif faceD[1] == 'W':
                while faceU[5] == 'W':
                    alg("U")
                alg("D R2")
            alg("y")

def solve_cross():
    make_daisy()
    for i in range(0,4):
        while not(faceU[7] == 'W' and faceF[1] == faceF[4]):
            alg("U")
        alg("F2")
        alg("y")

def solve_first_layer():
    solve_cross()
    while not ( (faceD[6] == 'W' and (faceB[8] == faceB[4]) and (faceL[6] == faceL[4]) ) and ( faceD[8] == 'W' and (faceB[6] == faceB[4]) and (faceR[8] == faceR[4]) ) and ( faceD[0] == 'W' and (faceF[6] == faceF[4]) and (faceL[8] == faceL[4]) ) and (faceD[2] == 'W' and (faceR[6] == faceR[4]) and (faceF[8] == faceF[4]) ) ):
        for i in range(0,4):   
            if faceR[0] == 'W' and (faceF[2] == faceF[4]) and (faceU[8] == faceR[4]):
                sexy_move()
            elif faceR[6] == 'W' and (faceF[8] == faceR[4]) and (faceD[2] == faceF[4]):
                sexy_move()
                sexy_move()
            elif faceU[8] == 'W' and (faceF[2] == faceR[4]) and (faceR[0] == faceF[4]):
                sexy_move()
                sexy_move()
                sexy_move()
            elif faceF[8] == 'W' and (faceD[2] == faceR[4]) and (faceR[6] == faceF[4]):
                sexy_move()
                sexy_move()
                sexy_move()
                sexy_move()
            elif faceF[2] == 'W' and (faceU[8] == faceF[4]) and (faceR[0] == faceR[4]):
                sexy_move()
                sexy_move()
                sexy_move()
                sexy_move()
                sexy_move()
            else:
                alg("U")
        if (faceD[2] == 'W' or faceF[8] == 'W' or faceR[6] == 'W') and not (faceF[8] == faceF[4] and faceR[6] == faceR[4] and faceD[2] == 'W'):
            sexy_move()
        alg("y")



def solve_second_layer():
    solve_first_layer()
    while not ( ((faceF[5] == faceF[4]) and (faceR[3] == faceR[4])) and ((faceR[5] == faceR[4]) and (faceB[3] == faceB[4])) and ((faceB[5] == faceB[4]) and (faceL[3] == faceL[4])) and ((faceF[3] == faceF[4]) and (faceL[5] == faceL[4])) ):
        for i in range(0,4):
            if faceF[1] == faceF[4]:
                if faceU[7] == faceL[4]:
                    alg("U' L' U L F' L F L'")
                elif faceU[7] == faceR[4]:
                    alg("U R U' R' F R' F' R")
            alg("U")
        if ((faceF[5] != 'Y') and (faceR[3] != 'Y')) and ((faceF[5] != faceF[4]) or (faceR[3] != faceR[4])):
            alg("U R U' R' F R' F' R")
        elif (faceF[3] != 'Y') and (faceL[5] != 'Y') and ((faceF[3] != faceF[4]) or (faceL[5] != faceL[4])):
            alg("U' L' U L F' L F L'")
        alg("y")

def solve_yellow():
    solve_second_layer()
    if faceU[1] != 'Y' and faceU[3] != 'Y' and faceU[5] != 'Y' and faceU[7] != 'Y':
        alg("F S R U R' U' F' S'")
    for i in range(0,4):
        if faceU[5] == 'Y' and faceU[7] == 'Y' and faceU[1] != 'Y' and faceU[3] != 'Y':
            alg("F S R U R' U' F' S'")
        else:
            alg("U")
    for i in range(0,2):
        if faceU[3] == 'Y' and faceU[5] =='Y' and faceU[7] != 'Y' and faceU[1] != 'Y':
            alg("F R U R' U' F'")
        else:
            alg("U")
    if faceU[1] == 'Y' and faceU[3] == 'Y' and faceU[5] == 'Y' and faceU[7] == 'Y':
        for i in range(0,4):
            if faceF[0] == 'Y' and faceF[2] == 'Y' and faceB[0] == 'Y' and faceB[2] == 'Y':
                alg("R U2 R' U' R U R' U' R U' R'")
            elif faceF[0] == 'Y' and faceF[2] == 'Y' and faceR[2] == 'Y' and faceL[0] == 'Y':
                alg("U R U2 R2 U' R2 U' R2 U2 R")
            elif faceF[2] == 'Y' and faceR[2] == 'Y' and faceB[2] == 'Y' and faceU[6] == 'Y':
                alg("R U R' U R U2 R'")
            elif faceF[0] == 'Y' and faceR[0] == 'Y' and faceL[0] == 'Y' and faceU[2] == 'Y':
                alg("R U2 R' U' R U' R'")
            elif faceF[0] == 'Y' and faceR[2] == 'Y':
                alg("R' F R B' R' F' R B")
            elif faceF[0] == 'Y' and faceB[2] == 'Y':
                alg("R M U R' U' R' M' F R F'")
            elif faceB[0] == 'Y' and faceB[2] == 'Y':
                alg("R2 D' R U2 R' D R U2 R")
            alg("U")

def solve_pll():
    solve_yellow()
    while not(faceF[1] == faceF[4] and faceR[1] == faceR[4] and faceL[1] == faceL[4] and faceB[1] == faceB[4] and faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4]):
        if checkSolved(): break
        for i in range(0,4):
            if not (faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4]):
                alg("U")
            else:
                break
        if faceF[1] == faceB[4] and faceB[1] == faceF[4] and faceR[1] == faceL[4] and faceL[1] == faceR[4] and faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4]:
            # H perm
            alg("M2 U' M2 U2 M2 U' M2")
            if checkSolved(): break

        if not(faceF[1] == faceL[4] and faceL[1] == faceF[4] and faceR[1] == faceB[4] and faceB[1] == faceR[4] and faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4]):
            #prep for Z perm
            alg("y")
        if faceF[1] == faceL[4] and faceL[1] == faceF[4] and faceR[1] == faceB[4] and faceB[1] == faceR[4] and faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4]:
            # Z perm
            alg("M2 U' M2 U' M' U2 M2 U2 M' U2")
            if checkSolved(): break
        for i in range(0,4):
            if not (faceB[0] == faceB[4] and faceB[1] == faceB[4] and faceB[2] == faceB[4] and faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4]):
                #prep for U perm
                alg("y")
            else:
                break
        while (faceB[0] == faceB[4] and faceB[1] == faceB[4] and faceB[2] == faceB[4] and faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceB[0] == faceB[4] and faceB[2] == faceB[4] and faceR[0] == faceR[4] and faceR[2] == faceR[4] and faceL[0] == faceL[4] and faceL[2] == faceL[4] and faceF[1] != faceF[4]):
            # U perm
            alg("M2 U' M' U2 M U' M2")
            if checkSolved(): break
        for i in range(0,4):
        # prep for T perm
            if not((faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceR[0] == faceR[4] and faceL[2] == faceL[4]) and (faceB[1] != faceB[4] or faceR[1] != faceR[4] or faceL[1] != faceL[4])):
                for i in range(0,4):
                    alg("U")
                    if ((faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceR[0] == faceR[4] and faceL[2] == faceL[4]) and (faceB[1] != faceB[4] or faceR[1] != faceR[4] or faceL[1] != faceL[4])):
                        break
            if ((faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceR[0] == faceR[4] and faceL[2] == faceL[4]) and (faceB[1] != faceB[4] or faceR[1] != faceR[4] or faceL[1] != faceL[4])):
                break
            alg("y")
        if ((faceF[0] == faceF[4] and faceF[2] == faceF[4] and faceR[0] == faceR[4] and faceL[2] == faceL[4]) and (faceB[1] != faceB[4] or faceR[1] != faceR[4] or faceL[1] != faceL[4])):
            alg("y")
            alg("R U R' U' R' F R2 U' R' U' R U R' F'")
            if checkSolved(): break
        elif not(faceF[1] == faceF[4] and faceR[1] == faceR[4] and faceL[1] == faceL[4] and faceB[1] == faceB[4] and faceF[0] == faceF[4] and faceR[2] == faceR[4]):
            alg("F R U' R' U' R U R' F' R U R' U' R' F R F'")
            if checkSolved(): break
        if checkSolved(): break
    

scramble()
play_solution(solve_pll)
update_3d()
ec = EditorCamera()
ec.position = (0, 0, 0)
ec.rotation = (30, -35, 0)
camera.z = -10
app.run()