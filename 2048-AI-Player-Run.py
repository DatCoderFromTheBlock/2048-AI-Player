from jogos import *

class Estado2048_22:
    def __init__(self, positions, to_move, score):
        
        assert to_move == "atacante" or to_move == "defensor"
        
        self.to_move = to_move
        
        self.positions = positions
        
        self.terminou = self.ve_se_terminou()
        
        self.score = score 
        
    def ve_se_terminou(self):
        #DEFENSOR WINS
        if len(self.moves()) == 0:
            return -1
        #GAME NOT FINISHED
        else:
            return 0
        
    def add_new_position(self, strPos):
        newPositions = self.positions.copy()
        newPositions[(int(strPos[0]), int(strPos[-1]))] = 2
        return Estado2048_22(newPositions, "atacante", self.score)

    def move_left(self):
        line0 = []
        line1 = []
        line2 = []
        line3 = []
        for i in range(0,4):
            for j in range(0,4):
                if (i,j) in self.positions.keys():
                    if i == 0:
                        line0.append(self.positions.get((i,j)))
                    elif i == 1:
                        line1.append(self.positions.get((i,j)))
                    elif i == 2:
                        line2.append(self.positions.get((i,j)))
                    else:
                        line3.append(self.positions.get((i,j)))
        
        line0 = self.merge_line(line0)
        line1 = self.merge_line(line1)
        line2 = self.merge_line(line2)
        line3 = self.merge_line(line3)
        
        newPositions = {}
        for i in range(0,len(line0)):
            newPositions[(0,i)] = line0[i]
        
        for i in range(0,len(line1)):
            newPositions[(1,i)] = line1[i]
        
        for i in range(0,len(line2)):
            newPositions[(2,i)] = line2[i]
        
        for i in range(0,len(line3)):
            newPositions[(3,i)] = line3[i]
        
        return Estado2048_22(newPositions, "defensor", self.score)
     
    def move_right(self):
        line0 = []
        line1 = []
        line2 = []
        line3 = []
        for i in range(0,4):
            for j in range(0,4):
                if (i,j) in self.positions.keys():
                    if i == 0:
                        line0.append(self.positions.get((i,j)))
                    elif i == 1:
                        line1.append(self.positions.get((i,j)))
                    elif i == 2:
                        line2.append(self.positions.get((i,j)))
                    else:
                        line3.append(self.positions.get((i,j)))
        
        #reverse para somar os da direita primeiro
        line0.reverse()
        line1.reverse()
        line2.reverse()
        line3.reverse()
        
        line0 = self.merge_line(line0)
        line1 = self.merge_line(line1)
        line2 = self.merge_line(line2)
        line3 = self.merge_line(line3)
 
        newPositions = {}
        for i in range(3, 3-len(line0), -1):
            newPositions[(0,i)] = line0[3-i]
        
        for i in range(3, 3-len(line1), -1):
            newPositions[(1,i)] = line1[3-i]
        
        for i in range(3, 3-len(line2), -1):
            newPositions[(2,i)] = line2[3-i]
        
        for i in range(3, 3-len(line3), -1):
            newPositions[(3,i)] = line3[3-i]
        
        return Estado2048_22(newPositions, "defensor", self.score)
    
    def move_top(self):
        column0 = []
        column1 = []
        column2 = []
        column3 = []
        for i in range(0,4):
            for j in range(0,4):
                if (i,j) in self.positions.keys():
                    if j == 0:
                        column0.append(self.positions.get((i,j)))
                    elif j == 1:
                        column1.append(self.positions.get((i,j)))
                    elif j == 2:
                        column2.append(self.positions.get((i,j)))
                    else:
                        column3.append(self.positions.get((i,j)))
        
        column0 = self.merge_line(column0)
        column1 = self.merge_line(column1)
        column2 = self.merge_line(column2)
        column3 = self.merge_line(column3)
        
        newPositions = {}
        for i in range(0,len(column0)):
            newPositions[(i,0)] = column0[i]
        
        for i in range(0,len(column1)):
            newPositions[(i,1)] = column1[i]
        
        for i in range(0,len(column2)):
            newPositions[(i,2)] = column2[i]
        
        for i in range(0,len(column3)):
            newPositions[(i,3)] = column3[i]
        
        return Estado2048_22(newPositions, "defensor", self.score)
    
    def move_bottom(self):
        column0 = []
        column1 = []
        column2 = []
        column3 = []
        
        for i in range(0,4):
            for j in range(0,4):
                if (i,j) in self.positions.keys():
                    if j == 0:
                        column0.append(self.positions.get((i,j)))
                    elif j == 1:
                        column1.append(self.positions.get((i,j)))
                    elif j == 2:
                        column2.append(self.positions.get((i,j)))
                    else:
                        column3.append(self.positions.get((i,j)))            
        
        #reverse para somar os de baixo primeiro
        column0.reverse()
        column1.reverse()
        column2.reverse()
        column3.reverse()
        
        column0 = self.merge_line(column0)
        column1 = self.merge_line(column1)
        column2 = self.merge_line(column2)
        column3 = self.merge_line(column3)
 
        newPositions = {}
        for i in range(3, 3-len(column0), -1):
            newPositions[(i,0)] = column0[3-i]
        
        for i in range(3, 3-len(column1), -1):
            newPositions[(i,1)] = column1[3-i]
        
        for i in range(3, 3-len(column2), -1):
            newPositions[(i,2)] = column2[3-i]
        
        for i in range(3, 3-len(column3), -1):
            newPositions[(i,3)] = column3[3-i]
        
        return Estado2048_22(newPositions, "defensor", self.score)
    
    def merge_line(self, line):
        for i in range(0, len(line) - 1):
            if (line[i] == line[i + 1]):
                line[i] = line[i] * 2
                self.score += line[i]
                line[i + 1] = 'blank_space'
                
        while 'blank_space' in line:
            line.remove('blank_space')
        return line
    
    def moves(self):
        moves = []
        #ATACANTE
        if self.to_move == "atacante":
            #ITERATE POSITIONS ONLY IF THE MOVES SET IS NOT FULL
            gen = (position for position in self.positions.keys() if len(moves) < 4)
            
            for position in gen:
                minLeft = None
                minRight = None
                minTop = None
                minBottom = None
                minLeftPosition = (-1,-1)
                minRightPosition = (-1,-1)
                minTopPosition = (-1,-1)
                minBottomPosition = (-1,-1)
                
                #CHECK LEFT
                if ("esquerda" not in moves):
                    #CHECKS IF EXISTS EMPTY POSITION TO THE LEFT
                    iterator = position[1] - 1
                    added = False
                    while iterator >= 0 and not added:
                        if (position[0], iterator) not in self.positions:
                            moves.append("esquerda")
                            added = True
                        iterator -= 1
                    
                #CHECK RIGHT
                if ("direita" not in moves):
                    #CHECKS IF EXISTS EMPTY POSITION TO THE RIGHT
                    iterator =  position[1] + 1
                    added = False
                    while iterator <= 3 and  not added:
                        if (position[0], iterator) not in self.positions:
                            moves.append("direita")
                            added = True
                        iterator += 1
                    
                #CHECK TOP
                if ("cima" not in moves):
                    #CHECKS IF EXISTS EMPTY POSITION TO THE TOP
                    iterator =  position[0] - 1
                    added = False
                    while iterator >= 0 and not added:
                        if (iterator, position[1]) not in self.positions:
                            moves.append("cima")
                            added = True
                        iterator -= 1
                
                #CHECK BOTTOM
                if ("baixo" not in moves):
                    #CHECKS IF EXISTS EMPTY POSITION TO THE BOTTOM
                    iterator =  position[0] + 1
                    added = False
                    while iterator <= 3 and not added:
                        if (iterator, position[1]) not in self.positions:
                            moves.append("baixo")
                            added = True
                        iterator += 1

                for p in self.positions.keys():
                    if p != position:
                        #HORIZONTAL
                        if p[0] == position[0]:

                            #CHECK LEFT
                            if minLeft is None and minLeftPosition == (-1,-1):
                                minLeft = abs(position[1] - p[1])
                                minLeftPosition = p
                            elif minLeft > abs(position[1] - p[1]):
                                minLeft = abs(position[1] - p[1])
                                minLeftPosition = p
                                
                            #CHECK RIGHT
                            if minRight is None and minRightPosition == (-1,-1):
                                minRight = abs(position[1] - p[1])
                                minRightPosition = p
                            elif minRight > abs(position[1] - p[1]):
                                minRight = abs(position[1] - p[1])
                                minRightPosition = p

                        #VERTICAL        
                        elif p[1] == position[1]:    
                            #CHECK TOP
                            if minTop is None and minTopPosition == (-1,-1):
                                minTop = abs(position[0] - p[0])
                                minTopPosition = p
                            elif minTop > abs(position[0] - p[0]):
                                minTop = abs(position[0] - p[0])
                                minTopPosition = p
                            #CHECK BOOTOM
                            if minBottom is None and minBottomPosition == (-1,-1):
                                minBottom = abs(position[0] - p[0])
                                minBottomPosition = p
                            elif minBottom > abs(position[0] - p[0]):
                                minBottom = abs(position[0] - p[0])
                                minBottomPosition = p
                            
                if "esquerda" not in moves and minLeftPosition != (-1, -1) and self.positions[minLeftPosition] == self.positions[position]:
                    moves.append("esquerda")
                if "direita" not in moves and minRightPosition != (-1, -1) and self.positions[minRightPosition] == self.positions[position]:
                    moves.append("direita")
                if "cima" not in moves and minTopPosition != (-1, -1) and self.positions[minTopPosition] == self.positions[position]:
                    moves.append("cima")
                if "baixo" not in moves and minBottomPosition != (-1, -1) and self.positions[minBottomPosition] == self.positions[position]:
                    moves.append("baixo")
            
        #DEFENSOR
        else:
            for i in range(0,4):
                for j in range(0,4):
                    if (i, j) not in self.positions:
                        moves.append(str(i) + ", " + str(j))
            
        return moves
    
    def display(self):
        maxLength = 0
        for position in self.positions.keys():
            if len(str(self.positions[position])) > maxLength:
                maxLength = len(str(self.positions[position]))
        for i in range(0, 4):
            for j in range(0,4):
                if (i, j) in self.positions:
                    print(" " + str(self.positions[(i,j)]) + "", end="")
                    for k in range(0,maxLength - len(str(self.positions[(i,j)]))):
                        print("_", end="")
                    print(" ", end="")

                else:
                    print(" ", end="")
                    for l in range(0,maxLength):
                        print("_", end="")
                    print(" ", end="")
            print()

        
class Jogo2048_22(Game):
    
    def __init__(self, initialPositions):
        assert(len(initialPositions) == 2)
        positions = {}
        for position in initialPositions:
            positions[position] = 2
        self.initial = Estado2048_22(positions, "atacante", 0)
        
    def actions(self, state):
        return state.moves()
        
    def result(self, state, move):
        newState = None
        #DEFENSOR
        if state.to_move == "defensor":
            newState = state.add_new_position(move)
        #ATACANTE
        else:
            if move == "esquerda":
                newState = state.move_left()
            elif move == "direita":
                newState = state.move_right()
            elif move == "cima":
                newState = state.move_top()
            else:
                newState = state.move_bottom()
        return newState

    def utility(self, state, player):
        return state.score if player == 'atacante' else -state.score
    
    def terminal_test(self, state):
        if state.terminou == -1:
            #DEFENSOR GANHOU
            return True
        else:
            return False
       
    def to_move(self, state):
        return state.to_move   

    def display(self, state):
        print()
        print("Jogo Atual:")
        state.display()
        print("Pontuação do atacante:", state.score)
        print("Pontuação do defensor:", -state.score)

        fim = self.terminal_test(state)
        if  fim:
            print("FIM do Jogo")
        else :
            print("Próximo jogador:{}\n".format(state.to_move))
        print()








class Jogador():
    def __init__(self, nome, fun):
        self.nome = nome
        self.fun = fun
    def display(self):
        print(nome+" ") 

def rand_player_22(game, state):
    return random.choice(state.moves())  

def obssesiveAttacker_22(game, state):
    moves = state.moves()
    if 'cima' in moves:
        return 'cima'
    elif 'esquerda' in moves:
        return 'esquerda'
    elif 'direita' in moves:
        return 'direita'
    else:
        return 'baixo'

def obssesiveDefensor_22(game, state):
    for i in range(0,4):
        for j in range(0,4):
            if (str(i) + ", " + str(j)) in state.moves():
                return (str(i) + ", " + str(j))
            
def hipolito_22(state, jogador):
    if jogador == "atacante":
        return state.score
    else:
        return -state.score
    




def biggest_value_in_corners(state):
    #HEURISTICA: Maior valor nos cantos
    corners = [(0,0), (0,3), (3,0), (3,3)]
    biggestValue = 0
    biggestPosition = (-1 , -1)
    for position in state.positions.keys():
        if biggestValue == 0 and biggestPosition == (-1, -1):
            biggestValue = state.positions[position]
            biggestPosition = position
        elif state.positions[position] > biggestValue:
            biggestValue = state.positions[position]
            biggestPosition = position
    if biggestPosition in corners:
        return 1
    else:
        return -1

def ordered_lines_and_columns(state):
    #HEURISTICA: Prioridade à ordenação das linhas e colunas
    nrOrdered = 0
    for i in range(0,4):
        horizontal = []
        vertical = []
        for j in range(0,4):
            if (i, j) in state.positions:
                horizontal.append(state.positions[(i, j)])
            if (j, i) in state.positions:
                vertical.append(state.positions[(j, i)])
        if horizontal == sorted(horizontal, reverse=False):
            nrOrdered += 1
        elif horizontal == sorted(horizontal, reverse=True):
            nrOrdered += 1
        else:
            nrOrdered -= 1

        if vertical == sorted(vertical, reverse=False):
            nrOrdered += 1
        elif vertical == sorted(vertical, reverse=True):
            nrOrdered += 1
        else:
            nrOrdered -= 1
        
        if nrOrdered > 4:
            return 1
        elif nrOrdered <= 2:
            return -1

"""        
def serpent(state):
    toReturn = 0
    # SERPENTE ------>
    #          <------  
    #          ------>
    #          <------
    magnitudeMatrix1 = [[32768,16384,8192,4096], 
                        [256, 512,1024,2048], 
                        [128, 64, 32, 16], 
                        [1, 2, 4, 8]]
    
    
    # SERPENTE <------
    #          ------>
    #          <------
    #          ------>
    magnitudeMatrix2 = [[13,14,15,16], 
                        [12,11,10, 9], 
                        [5, 6, 7, 8], 
                        [4, 3, 2, 1]]
    
    # SERPENTE | ^ | ^
    #          | | | |
    #          | | | |
    #          V | V |
        
    magnitudeMatrix3 = [[16,9,8,1], 
                        [15,10,7,2], 
                        [14,11,6,3], 
                        [13,12,5,4]]
    
    # SERPENTE ^ | ^ |
    #          | | | |
    #          | | | |
    #          | V | V
        
    magnitudeMatrix4 = [[13,12,5,4], 
                        [14,11,6,3], 
                        [15,10,7,2], 
                        [16, 9,8,1]]
    for i in range(0,4):
        for j in range(0,4):
            if (i,j) in state.positions.keys():
                toReturn += magnitudeMatrix1[i][j]
                #toReturn += magnitudeMatrix2[i][j]
                #toReturn += magnitudeMatrix3[i][j]
                #toReturn += magnitudeMatrix4[i][j]
    
    return toReturn
"""                
    
        
def nr_free_tiles(state):
    #HEURISTICA: Quanto menos free tiles pior é a escolha
    freeTiles = 16 - len(state.positions.keys())
    if freeTiles <= 2:
        return -1
    else:
        return 0

def adjacent_tiles_values(state):
    #HEURISTICA: Se as cassas ajacentes forem iguais ou se forem metade/doubro ou quadruplo/1/4
    casasBoas = 0
    for position in state.positions.keys():
        for p in state.positions.keys():
            minLeft = None
            minRight = None
            minTop = None
            minBottom = None
            minLeftPosition = (-1,-1)
            minRightPosition = (-1,-1)
            minTopPosition = (-1,-1)
            minBottomPosition = (-1,-1)
            
            if p != position:
                #HORIZONTAL
                if p[0] == position[0]:
    
                    #CHECK LEFT
                    if minLeft is None and minLeftPosition == (-1,-1):
                        minLeft = abs(position[1] - p[1])
                        minLeftPosition = p
                    elif minLeft > abs(position[1] - p[1]):
                        minLeft = abs(position[1] - p[1])
                        minLeftPosition = p
                        
                    #CHECK RIGHT
                    if minRight is None and minRightPosition == (-1,-1):
                        minRight = abs(position[1] - p[1])
                        minRightPosition = p
                    elif minRight > abs(position[1] - p[1]):
                        minRight = abs(position[1] - p[1])
                        minRightPosition = p
    
                #VERTICAL        
                elif p[1] == position[1]:    
                    #CHECK TOP
                    if minTop is None and minTopPosition == (-1,-1):
                        minTop = abs(position[0] - p[0])
                        minTopPosition = p
                    elif minTop > abs(position[0] - p[0]):
                        minTop = abs(position[0] - p[0])
                        minTopPosition = p
                    #CHECK BOOTOM
                    if minBottom is None and minBottomPosition == (-1,-1):
                        minBottom = abs(position[0] - p[0])
                        minBottomPosition = p
                    elif minBottom > abs(position[0] - p[0]):
                        minBottom = abs(position[0] - p[0])
                        minBottomPosition = p
    
                if minLeftPosition != (-1, -1) and minLeft is not None:
                    if minLeft == 1:
                        value = 0
                        if state.positions[p] // state.positions[minLeftPosition] > 0:
                            value = state.positions[p] // state.positions[minLeftPosition]
                            
                        elif state.positions[minLeftPosition] // state.positions[p] > 0:
                            value =  state.positions[minLeftPosition] // state.positions[p]
      
                        if value == 1:
                            casasBoas += 1
                        elif value == 2:
                            casasBoas += 1
                        elif value == 4: # este valor e para tentar ter adjacente valores 4 vezes maiores/menores, para jogadas futuras
                            casasBoas += 1
                            
                if minRightPosition != (-1, -1) and state.positions[p] == state.positions[minRightPosition]:
                    if minRight == 1:
                        value = 0
                        if state.positions[p] // state.positions[minRightPosition] > 0:
                            value = state.positions[p] // state.positions[minRightPosition]
                            
                        elif state.positions[minRightPosition] // state.positions[p] > 0:
                            value =  state.positions[minRightPosition] // state.positions[p]
      
                        if value == 1:
                            casasBoas += 1
                        elif value == 2:
                            casasBoas += 1
                        elif value == 4:
                            casasBoas += 1
    
                if minTopPosition != (-1, -1) and state.positions[p] == state.positions[minTopPosition]:
                    if minTop == 1:
                        value = 0
                        if state.positions[p] // state.positions[minTopPosition] > 0:
                            value = state.positions[p] // state.positions[minTopPosition]
                            
                        elif state.positions[minTopPosition] // state.positions[p] > 0:
                            value =  state.positions[minTopPosition] // state.positions[p]
      
                        if value == 1:
                            casasBoas += 1
                        elif value == 2:
                            casasBoas += 1
                        elif value == 4:
                            casasBoas += 1
                if minBottomPosition != (-1, -1) and state.positions[p] == state.positions[minBottomPosition]:
                    if minBottom == 1:
                        value = 0
                        if state.positions[p] // state.positions[minBottomPosition] > 0:
                            value = state.positions[p] // state.positions[minBottomPosition]
                            
                        elif state.positions[minBottomPosition] // state.positions[p] > 0:
                            value =  state.positions[minBottomPosition] // state.positions[p]
      
                        if value == 1:
                            casasBoas += 1
                        elif value == 2:
                            casasBoas += 1
                        elif value == 4:
                            casasBoas += 1
    casasBoas = casasBoas / 2
    if casasBoas >= 8:
        return 1
    else:
        return 0

def test_player_22(state, jogador):
    if jogador == "atacante":
        return nr_free_tiles(state)
    else:
        return -nr_free_tiles(state)

def func_ataque_22(state, jogador):
        
        rewards = 0
        
        rewards += biggest_value_in_corners(state)
        
        rewards += ordered_lines_and_columns(state)

        rewards += nr_free_tiles(state) * 1000
        
        #rewards += adjacent_tiles_values(state)
        
        return  state.score + rewards
    

    
def func_defesa_22(state, jogador):
    
        rewards = 0
        
        rewards += biggest_value_in_corners(state)
        
        rewards += ordered_lines_and_columns(state)

        rewards += nr_free_tiles(state) * 1000
        
        #rewards += adjacent_tiles_values(state)
        
        return -state.score - rewards

def joga2048_22(jog1, jog2):
    game = Jogo2048_22({(3,2), (3,3)})
    estado=game.initial
    proxjog = jog1
    lista_jogadas=[]
    while not game.terminal_test(estado):
        jogada = proxjog.fun(game, estado)
        estado=game.result(estado,jogada)
        lista_jogadas.append((proxjog.nome, jogada))
        proxjog = jog2 if proxjog == jog1 else jog1
    return estado.score


from func_timeout import func_timeout, FunctionTimedOut
def joga204811com_timeout_22(jog1, jog2, nsec, verbose = False):
    game = Jogo2048_22({(3,2), (3,3)})
    estado=game.initial
    proxjog = jog1
    lista_jogadas=[]
    while not game.terminal_test(estado):
        try:
            ReturnedValue = func_timeout(nsec, proxjog.fun, args=(game, estado))
        except FunctionTimedOut:
            print("pim!", proxjog.nome)
            ReturnedValue = None    
        jogada = ReturnedValue
        if jogada == None:
            estado.terminou = -1 if proxjog==jog2 else 0 
            return estado.score
        else:
            estado=game.result(estado,jogada)
            if verbose:
                game.display(estado)
            lista_jogadas.append((proxjog.nome, jogada))
            proxjog = jog2 if proxjog == jog1 else jog1
    return (estado, estado.score)

depth = 2

hipolitoA = Jogador("hipolitoAtacante",
                  lambda game, state:
                  alphabeta_cutoff_search_new(state, game, depth, eval_fn = hipolito_22))

hipolitoD = Jogador("hipolitoDefensor",
                  lambda game, state:
                  alphabeta_cutoff_search_new(state, game, depth, eval_fn = hipolito_22))
    
bestPlayerA = Jogador("melhorAtacante",
                  lambda game, state:
                  alphabeta_cutoff_search_new(state, game, depth, eval_fn = func_ataque_22))

bestPlayerD = Jogador("melhorDefensor",
                  lambda game, state:
                  alphabeta_cutoff_search_new(state, game, depth, eval_fn = func_defesa_22))

testPlayerA = Jogador("testeAtacante",
                  lambda game, state:
                  alphabeta_cutoff_search_new(state, game, depth, eval_fn = test_player_22))

testPlayerD = Jogador("testeDefensor",
                  lambda game, state:
                  alphabeta_cutoff_search_new(state, game, depth, eval_fn = test_player_22))

randA = Jogador("aleatorioAtacante", rand_player_22)
randD = Jogador("aleatorioDefensor", rand_player_22)

obsA = Jogador("atacanteObsessivo", obssesiveAttacker_22)
obsD = Jogador("defensorObsessivo", obssesiveDefensor_22)
    
listaJog = [hipolitoA, bestPlayerA, testPlayerA, randA, obsA]
listaAdv = [hipolitoD, bestPlayerD, testPlayerD, randD, obsD]



"""    
listOfGames = []
for i in range (0, 100):
    value = joga204811com_timeout_22(bestPlayerA, hipolitoD, 10)
    print(str(i + 1) + ": " + str(value))
    listOfGames.append(value)
print("Média Melhor Atacante Vs Hipolito")
print(sum(listOfGames[1]) / len(listOfGames[1]))
"""
"""
listOfGames2 = []
for i in range (0, 100):
    value = joga204811com_timeout_22(hipolitoA, hipolitoD, 10)
    print(str(i + 1) + ": " + str(value))
    listOfGames2.append(value)
print("Média Hipolito Vs Hipolito")
print(sum(listOfGames2[1]) / len(listOfGames2))
"""
"""
listOfGames3 = []
for i in range (0, 100):
    value = joga204811com_timeout_22(hipolitoA, bestPlayerD, 10)
    print(str(i + 1) + ": " + str(value))
    listOfGames3.append(value)
print("Média Hipolito Vs Melhor Defensor")
print(sum(listOfGames3[1]) / len(listOfGames3))
"""  

def joga_2048_NN_22(listaJog, listaAdv, n=1,nsec=1):
    lista_jogos=[]
    for jog in listaJog:
        for adv in listaAdv:
            if jog != adv:
                for i in range(n):
                    lista_jogos.append((jog.nome, adv.nome, joga204811com_timeout_22(jog,adv,nsec)[1]))
    return lista_jogos

lista = joga_2048_NN_22(listaJog, listaAdv, 2,1)
for elem in lista:
    print(elem)
