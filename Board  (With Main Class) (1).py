import copy


class Board:
    def __init__(self):
        self.size=8
        self.board=[]
        self.init_board()
    def init_board(self):
        self.board=[["." for _ in range(self.size)] for _ in range(self.size)]
        self.board[3][3]="W" 
        self.board[3][4]="B"
        self.board[4][3]="B"
        self.board[4][4]="W"
    def print_board(self):
        print("  1 2 3 4 5 6 7 8")

        for i in range(self.size): 
          print(i + 1, end=" ")  
          for j in range(self.size):
             print(self.board[i][j], end=" ")

          print()
        
    def get_Valid_Moves(self,player):
        opponent = "W" if player == "B" else "B"
        valid_moves=[]
        directions = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1),
            (-1, -1), (-1, 1),
            (1, -1), (1, 1)]
        for i in range(self.size):
          for j in range(self.size):    
            if self.board[i][j] != ".":
                continue
            for dx, dy in directions:
              x, y = i + dx, j + dy
              found_opponent = False
              while 0<=x<self.size and 0<=y<self.size:
              
               if self.board[x][y] == opponent:
                   found_opponent = True
               elif self.board[x][y] == player:
                    if found_opponent:
                        valid_moves.append((i, j))
                        break
               else:  
                break 
               x += dx
               y += dy
              
        return valid_moves
              
    def apply_move(self, player, move):
     i,j = move
     opponent = "W" if player == "B" else "B"

     directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1),
        (-1, -1), (-1, 1),
        (1, -1), (1, 1)
     ]

     self.board[i][j] = player 

     for dx, dy in directions:
        x, y = i + dx, j + dy
        pieces_to_flip = []

        while 0 <= x < self.size and 0 <= y < self.size:
            if self.board[x][y] == opponent:
                pieces_to_flip.append((x, y))

            elif self.board[x][y] == player:
                for px, py in pieces_to_flip:
                    self.board[px][py] = player
                break

            else:
                break

            x += dx
            y += dy
    def count_discs(self):
     black = 0
     white = 0

     for i in range(self.size):
        for j in range(self.size):
            if self.board[i][j] == "B":
                black += 1
            elif self.board[i][j] == "W":
                white += 1

     return black, white
    
    def game_over(self):
     if not self.get_Valid_Moves("B") and not self.get_Valid_Moves("W"):
        return True
     return False
#-----------------------------------------------------------------------------
    #Minimax algorithm :
    import copy
    
    #nomber of nodes evaluated by the minimax algorithm
    nodes_evaluated = 0#minimax زي عداد كل ما تتنادى > يزيد ب 1
    
    #person who play :
    Ai=1
    opponent=-1

    #cost of each position on the board for the evaluation function
    whights=[[10,-3,5,5,5,5,-3,10],
             [-3,-5,1,1,1,1,-5,-3],
             [5,1,2,2,2,2,1,5],
             [5,1,2,3,3,2,1,5],
             [5,1,2,3,3,2,1,5],
             [5,1,2,2,2,2,1,5],
             [-3,-5,1,1,1,1,-5,-3],
             [10,-3,5,5,5,5,-3,10]]
    
    #heuristic evaluation function for the minimax algorithm
    def Heuristic(self, board):
        #startng score is 0 in the start of the game:
        score=0
        #بنلف علي كل خانات اللوحة :
        for i in range(8):
            for j in range(8):
                if board[i][j]==self.Ai:
                    score+=self.whights[i][j]
                elif board[i][j]==self.opponent:
                    score-=self.whights[i][j]
        return score
    
    #minimax method
    def minimax(self, board, depth, maximizing_player):
        global nodes_evaluated
        nodes_evaluated += 1
        player=self.Ai if maximizing_player else self.opponent
        valid_moves=self.get_Valid_Moves(player)
        if depth == 0 or self.game_over():
            return self.Heuristic(self.board)

        if maximizing_player:
            max_eval = float('-inf')
            for move in valid_moves:
                new_board = copy.deepcopy(board)
                new_board.apply_move(new_board, player, move)
                eval = self.minimax(new_board, depth - 1, False)
                max_eval = max(max_eval, eval)
            return max_eval
        else:
            min_eval = float('inf')
            for move in valid_moves:
                new_board = copy.deepcopy(self.board)
                new_board.apply_move(new_board, player, move)
                eval = self.minimax(new_board, depth - 1, True)
                min_eval = min(min_eval, eval)
            return min_eval
        
    def find_best_move(self, depth):
        global nodes_evaluated
        nodes_evaluated = 0
        best_move = None
        best_score = float('-inf')
        valid_moves=self.get_Valid_Moves(self.Ai)
        move_score = []
        for move in valid_moves:
            new_board = copy.deepcopy(self.board)
            new_board.apply_move(new_board, self.Ai, move)
            score = self.minimax(new_board, depth - 1, False)
            move_score.append((move,score))
            if score > best_score:
                best_score = score
                best_move = move
        return best_move, best_score, nodes_evaluated
#------------------------------------------------------------------------------------------------------------
#Game Engine And Rules

def play_game():
   game_board = Board()
   print("--- Welcome To Otheilo AI ---")
   print("Select Game Mode : \n1. Human VS AI \n2. AI VS AI")
   mode = input("Enter Your Choice (1 or 2) : ")
   depth = int(input("Enter AI Depth (from 1 to 5) : "))
   current_player = "B"

   while not game_board.game_over():
      game_board.print_board()
      black_count , white_count = game_board.count_discs()
      print(f"Scores --> Black : {black_count} , White : {white_count}")
      valid_moves = game_board.get_Valid_Moves(current_player)
      print(f"All Legal Movrs : {valid_moves}")

      if not valid_moves :
        print(f"Player {current_player} has no valid moves : PASS!")
        current_player = "W" if current_player == "B" else "B"
      else :
         if mode == 1 & current_player == "B" :
            print("It's Your Turn!")
            row = int(input("Enter Row Number (from 1 to 8) : ")) -1
            col = int(input("Enter Column Number (from 1 to 8) : ")) -1
            if (row , col) in valid_moves :
               game_board.apply_move(current_player , (row , col))
            else :
               print("Invalid Move , Try Again")
         elif mode == 1 & current_player == "W" :
            best_move , score , nodes = game_board.find_best_move(depth) 
            print(f"AI Chose Move : {best_move}") 
            print(f"Heuristic Score : {score}")
            print(f"Nodes Evaluated : {nodes}")

            game_board.apply_move(current_player , best_move)
         elif mode == 2 :
            best_move , score , nodes = game_board.find_best_move(depth) 
            print(f"AI Chose Move : {best_move}") 
            print(f"Heuristic Score : {score}")
            print(f"Nodes Evaluated : {nodes}")

            game_board.apply_move(current_player , best_move)
     
      if current_player == "B" :
         current_player = "W"
      else :
         current_player = "B"   
   
   print("--- The Game Is Over ---")
   game_board.print_board()
   print(f"Final Score --> Black : {black_count} , White : {white_count}")

   if black_count > white_count :
      print("The Winner Is Black!")
   elif white_count > black_count :
      print("The Winner Is White!")
   else :
      print("It's a Draw!")         

class main:
    play_game()