import random
import time

board = [' ',' ',' ',
         ' ',' ',' ',
         ' ',' ',' ']

#先定义所有游戏会用到的玩法(def all the things first)
def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("------------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("------------")
    print(f"{board[6]} | {board[7]} | {board[8]}")               #←这是设计棋盘的code(the code design the board)

def check_winner(board, player):
    winning_combination = [
        [0,1,2], [3,4,5], [6,7,8],      #横(line)
        [0,3,6], [1,4,7], [2,5,8],      #直线(straigh line)
        [0,4,8], [2,4,6]                #对角线(cornor line)
    ]
    for combo in winning_combination:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
    return False

def get_ai_move(board, difficulty, win_move, block_move):
    empty_positions = [i for i in range(9) if board[i]==" "]

    if difficulty == 1: 
        return random.choice(empty_positions)
    
    elif difficulty == 2:
        if random.random() < 0.6:
            #智能策略(AI)
            if win_move is not None:
                return win_move
            elif block_move is not None:
                return block_move
            elif board[4] == " ":
                return 4
            else:
                corners = [0, 2, 6, 8]
                available_corners = [i for i in corners if board[i] == " "]
                if available_corners:
                    return random.choice(available_corners)
                else:
                    return random.choice(empty_positions)
        else:
            return random.choice(empty_positions)

    else:
        if win_move is not None:
            return win_move
        elif block_move is not None:
            return block_move
        elif board[4] == " ":
            return 4
        else:
            corners = [0, 2, 6, 8]
            available_corners = [i for i in corners if board[i] == " "]
            if available_corners:
                return random.choice(available_corners)
            else:
                return random.choice(empty_positions)

#记分板
score_ai = 0
score_player = 0
tie_round = 0
print(f"{score_ai} : {score_player}\n"
      f"Tie round:{tie_round}")

#选择难度(choose the difficult)
while True:      
    try:                              #←玩家输入(player enter)
        difficulty = int(input("Please choose the difficult 1-3:\n" \
        "请选择难度1-3： "))
        if difficulty in [1, 2, 3]:
            break
        else:
            print("Please enter the number between 1-3!\n" \
        "请输入1-3之间的数字! ")
    except ValueError:
            print("Invalid input! Please enter an integer.\n" \
        "请输入有效数字！")
             
#主游戏循环(The game main loop)               
while True:
    board = [' '] * 9
    winning_combination = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    print_board(board)                
    
    #选择谁先开始
    first_player = random.choice(["玩家", "电脑"])
    print(f"硬币投掷中...")
    time.sleep(1.5)
    print(f"投掷结果,{first_player}先走")

    current_player = first_player

    #单局游戏循环(A round of game)
    while True:
        if current_player == "玩家":
            #玩家回合(player's turn)
            while True:
                try:
                    player_move = int(input("请选择位置(1-9):")) - 1
                    if 0 <= player_move <= 8 and board[player_move] == " ":
                        board[player_move] = "X"
                        break
                    else:
                        print("位置无效或已被占用，请重新选择！")
                except ValueError:
                    print("请输入1-9之间的数字")

            print_board(board)

            #check player(检查玩家是否胜利)
            if check_winner(board,"X"):
                print("🎉 恭喜你赢了！")
                score_player += 1
                break

            #check tie（检查平局）
            if " " not in board:
                print("🤝 平局！")
                tie_round += 1
                break
            
            current_player = '电脑'

        elif current_player == '电脑':
            #AI回合(AI Turn)
            print("🤖 AI思考中...")
            time.sleep(1.5)

            # 寻找AI获胜的位置
            win_move = None
            for i in range(9):
                if board[i] == " ":
                    board[i] = "O"
                    if check_winner(board, "O"):
                        win_move = i
                    board[i] = " "
                    if win_move is not None:
                        break
        
           #寻找阻挡玩家位置
            block_move = None
            if win_move is None:
                for i in range(9):
                    if board[i] == " ":
                        board[i] = "X"
                        if check_winner(board, "X"):
                            block_move = i
                        board[i] = " "
                        if block_move is not None:
                            break
        
         #获取AI移动
            ai_move = get_ai_move(board, difficulty, win_move, block_move)
            board[ai_move] = 'O'
            print(f"🤖 AI选择了位置 {ai_move + 1}")
            print_board(board)

            #检查AI是否胜利
            if check_winner(board,"O"):
                 print("😢 你输了！")
                 score_ai += 1
                 break
        
            #检查平局
            if " " not in board:
                print("🤝 平局！")
                tie_round += 1
                break
            
            current_player ='玩家'

    print(f"玩家:{score_player} —— 电脑{score_ai}\n"
        f"Tie round:{tie_round}")

#询问是否继续
    play_again = input("\n是否再玩一局？(y/n):").lower()
    if play_again != 'y':
        print("感谢游玩!下次再见!")
        break
       