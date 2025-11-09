# Игра "Крестики-Нолики"

# текущее состояние игрового поля
def display_board (board):
    print ('----------')
    for i in range (3):
        print (f' | {board[i][0]} | {board[i][1]} | {board[i][2]} |')
        print('----------')

# запрашиваем у игрока ход и возвращаем координаты хода
def get_player_move (player, board):
    while True:
        row = int(input(f'Игрок {player}, введите свой ход (строка от 0 до 2): '))
        col = int(input(f'Игрок {player}, введите свой ход (столбец от 0 до 2): '))
        print (f'Ваш ход: строка {row} и столбец {col}')
        if (row >= 0 and col <= 2) and (col >= 0 and col <= 2):
            if board[row][col] == '':
                return row,col
            else:
                print ('Эта ячейка уже занята! Попробуйте выбрать другую')
        else:
            print ('Координаты ячейки должны быть от 0 до 2')

# проверка выиграл ти текущий игрок
def check_win (board, player):
    for row in range (3):
        if all (board[row][a] == player for a in range (3)):
            return True
    for col in range (3):
        if all (board[b][col] == player for b in range (3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

#проверка ничья
def check_draw (board):
    for row in range (3):
        for col in range(3):
            if board[row][col] == '':
                return False
    return True

# запуск игры
def game_start ():
    board = [['' for _ in range (3)] for _ in range (3)]
    current_player = 'X'
    game_over = False
    print ('Добро пожаловать в игру "крестики-нолики" (игровое поле нумеруется от 0 до 2)')
    while not game_over:
        display_board (board)
        row,col = get_player_move (current_player, board)
        board[row][col] = current_player
        if check_win (board, current_player):
            display_board (board)
            print (f'Игрок {current_player} победил!')
            game_over = True
        elif check_draw (board):
            display_board(board)
            print(f'Ничья. Игра окончена')
            game_over = True
        else:
            current_player = '0' if current_player == 'X' else 'X'

if __name__ == '__main__':
    game_start ()


