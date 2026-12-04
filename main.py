from drafter import *
from dataclasses import dataclass

set_website_title("DocuChess")
set_site_information(
    author="Patrick McLaughlin",
    description="Record chess games for documentation.",
    sources="Thanks to the Drafter Documentation site.",
    planning="",
    links=["https://github.com/pat-mclaughlin/chess-game-documentation"]
)
hide_debug_information()
set_website_framed(False)


@dataclass 
class Game:
    opponent: str
    moves: list[str]
    is_white: bool
    results: str
    result_factor: str
    date: str

@dataclass
class State:
    library: list[Game]
    current_game: Game
    search_term: str
    search_type: str
    sort_option: str

test_library = [
    Game(
        opponent="Alice",
        moves=["e4|e5", "Nf3|Nc6", "Bb5|a6", "Bxc6|dxc6", "Nxe5|Qd4", "Nf3|Qxe4+", "Qe2|Qxe2#"],
        is_white=False,
        results="Win",
        result_factor="Checkmate",
        date="2026-11-15"
    ),
    Game(
        opponent="Bob",
        moves=["d4|Nf6", "c4|g6", "Nc3|Bg7", "e4|d6", "Nf3|O-O", "Be2|e5"],
        is_white=False,
        results="Loss",
        result_factor="Timeout",
        date="2026-11-14"
    ),
    Game(
        opponent="Charlie",
        moves=["e4|c5", "Nf3|d6", "d4|cxd4", "Nxd4|Nf6", "Nc3|a6"],
        is_white=True,
        results="Draw",
        result_factor="Stalemate",
        date="2026-11-12"
    ),
    Game(
        opponent="Patrick",
        moves=["e4|e5", "O-O-O|d6", "d4|"],
        is_white=False,
        results="Incomplete",
        result_factor="Abandonment",
        date="2006-01-02"
    )
]


test_state = State(test_library,test_library[0],"Pat","Opponent","Latest")


def list_moves(list: list[str]) -> str:
    '''
    Converts a list of recorded chess moves into
    a numbered string format for display.

    Args:
        list (list[str]): A list of chess moves,
            where each move contains a white move
            and black move separated by "|".

    Returns:
        str: The formatted move list, or
            "No Moves Recorded" if the list is empty.
    '''
    if not list:
        return "No Moves Recorded"
    updated_list = []
    for move_index, move in enumerate(list):
        split_move = move.split("|")
        first_move = split_move[0]
        second_move = split_move[1]
        updated_list.append(str(move_index+1) +". " + first_move + " " + second_move)
    move_string = "\n".join(updated_list).strip()
    return move_string

assert_equal(list_moves(["e4|e5","Kf5|e1","O-O|O-O-O"]),"1. e4 e5\n2. Kf5 e1\n3. O-O O-O-O")

def date_to_int(date: str) -> int:
    '''
    Converts a date string into an integer
    for easier comparison and sorting.

    Args:
        date (str): A date in YYYY-MM-DD format.

    Returns:
        int: The date represented as an integer.
    '''
    new_date = date.replace("-","")
    return int(new_date)

assert_equal(date_to_int("2008-05-14"),20080514)

def count_moves(game: Game) -> int:
    '''
    Counts the number of turns recorded
    in a chess game.

    Args:
        game (Game): The game to analyze.

    Returns:
        int: The number of recorded turns.
    '''
    count = 0
    for turn in game.moves:
        count += 1
    return count
assert_equal(count_moves(test_library[0]),7)
def sort_games(key: str, list: list[Game]) -> list[Game]:
    '''
    Sorts a list of games according to
    the selected sorting option.

    Args:
        key (str): The selected sorting option.
        list (list[Game]): The games to sort.

    Returns:
        list[Game]: A sorted copy of the game list.
    '''
    change_made = True
    sorted_list = []
    for game in list:
        sorted_list.append(game)
    if key == "Opponent":
        while change_made:
            change_made = False
            for game_index in range(0,len(list)-1):
                if sorted_list[game_index].opponent > sorted_list[game_index+1].opponent:
                    temp = sorted_list[game_index]
                    sorted_list[game_index] = sorted_list[game_index+1]
                    sorted_list[game_index+1] = temp
                    change_made = True
    if key == "Earliest":
        while change_made:
            change_made = False
            for game_index in range(0,len(list)-1):
                if date_to_int(sorted_list[game_index].date) > date_to_int(sorted_list[game_index+1].date):
                    temp = sorted_list[game_index]
                    sorted_list[game_index] = sorted_list[game_index+1]
                    sorted_list[game_index+1] = temp
                    change_made = True
    if key == "Latest":
        while change_made:
            change_made = False
            for game_index in range(0,len(list)-1):
                if date_to_int(sorted_list[game_index].date) < date_to_int(sorted_list[game_index+1].date):
                    temp = sorted_list[game_index]
                    sorted_list[game_index] = sorted_list[game_index+1]
                    sorted_list[game_index+1] = temp
                    change_made = True
    if key == "Num. of Moves":
        while change_made:
            change_made = False
            for game_index in range(0,len(list)-1):
                if count_moves(sorted_list[game_index]) < count_moves(sorted_list[game_index+1]):
                    temp = sorted_list[game_index]
                    sorted_list[game_index] = sorted_list[game_index+1]
                    sorted_list[game_index+1] = temp
                    change_made = True  
    return sorted_list
assert_equal(sort_games("Latest",test_library),test_library)
def filter_games(term: str, type: str, list: list[Game]) -> list[Game]:
    '''
    Filters games according to the chosen
    search term and category.

    Args:
        term (str): The search term.
        type (str): The category being searched.
        list (list[Game]): The games to search.

    Returns:
        list[Game]: Games matching the search.
    '''
    filtered_list = []
    if not term.strip():
        return list
    if type == "Opponent":
        for game in list:
            if term.strip().lower() in game.opponent.lower():
                filtered_list.append(game)
    if type == "General Outcome":
        for game in list:
            if term.strip().lower() == game.results.lower():
                filtered_list.append(game)
    if type == "Date":
        for game in list:
            if term.strip() == game.date:
                filtered_list.append(game)
    return filtered_list
assert_equal(filter_games("","Opponent",test_library),test_library)
def legal_notation(move: str)-> bool:
    '''
    Determines whether a chess move follows
    supported algebraic notation rules.

    Args:
        move (str): The move to validate.

    Returns:
        bool: True if the move is valid,
            otherwise False.
    '''
    if not move:
        return False
    if move == "...":
        move = ""
        return True
    if move == "O-O" or move == "O-O-O" or move == "O-O+" or move == "O-O-O+" or move == "O-O#" or move == "O-O-O#":
        return True
    for char in move:
        if char not in "abcdefgh12345678KQRBNKQRBNx+#=":
            return False
    for i, char in enumerate(move):
        if char in "#+":
            if i != len(move) -1:
                return False
        if char in "12345678":
            if i == 0:
                return False
            if move[i-1] not in "abcdefghKQRBN":
                return False
        if char == "=":
            if i == len(move) - 1:
                return False
            if move[i+1] not in "QRBN":
                return False
    return True
assert_equal(legal_notation("O-O-O#"),True)
def result_stats(games: list[Game])-> list[int]:
    '''
    Counts each game outcome stored
    in the game library.

    Args:
        games (list[Game]): The games to analyze.

    Returns:
        list[int]: Wins, losses, draws,
            and incomplete games.
    '''
    if not games:
        return [0,0,0,0]
    wins = 0
    losses = 0
    draws = 0
    incompletes = 0
    for game in games:
        result = game.results
        if result == "Win":
            wins +=1
        elif result == "Loss":
            losses += 1
        elif result == "Draw":
            draws += 1
        else:
            incompletes += 1
    return [wins,losses,draws,incompletes]
assert_equal(result_stats(test_library),[1,1,1,1])
def color_played(games: list[Game]) -> list[int]:
    '''
    Counts games played as White and Black.

    Args:
        games (list[Game]): The games to analyze.

    Returns:
        list[int]: White games and Black games.
    '''
    if not games:
        return [0,0]
    whites = 0
    blacks = 0
    for game in games:
        if game.is_white:
            whites += 1
        else:
            blacks += 1
    return [whites,blacks]
assert_equal(color_played(test_library),[1,3])
def completed_games(games: list[Game]) -> list[Game]:
    '''
    Creates a list containing only
    completed chess games.

    Args:
        games (list[Game]): The games to filter.

    Returns:
        list[Game]: Completed games only.
    '''
    filtered = []
    for game in games:
        if game.results != "Incomplete":
            filtered.append(game)
    return filtered

assert_equal(completed_games(test_library),[test_library[0],test_library[1],test_library[2]])


def game_to_pgn(game: Game)-> str:
    '''
    Converts a recorded game into
    Portable Game Notation format.

    Args:
        game (Game): The game to convert.

    Returns:
        str: The game's PGN representation.
    '''
    date = game.date.replace("-",".")
    if game.is_white:
        white = "You"
        black = game.opponent
        if game.results == "Win":
            result = "1-0"
        elif game.results == "Loss":
            result = "0-1"
        elif game.results == "Draw":
            result = "1/2-1/2"
        else:
            result = "*"     
    else:
        white = game.opponent
        black = "You"
        if game.results == "Win":
            result = "0-1"
        elif game.results == "Loss":
            result = "1-0"
        elif game.results == "Draw":
            result = "1/2-1/2"
        else:
            result = "*"
    pgn_moves = ""
    for i in range(len(game.moves)):
        moves = game.moves[i].split("|")
        pgn_moves += str(i+1) + ". "
        pgn_moves += moves[0]
        if len(moves)>1 and moves[1]:
            pgn_moves += " " + moves[1]
        pgn_moves += " "
    pgn = ('[Event "Casual Game"]\n'
    '[Date "'+date+'"]\n'
    '[White "'+white+'"]\n'
    '[Black "'+black+'"]\n'
    '[Result "'+result+'"]\n'
    +pgn_moves
    + result
    )

    return pgn
test_pgn = ('[Event "Casual Game"]\n[Date "2026.11.15"]\n[White "Alice"]\n'
'[Black "You"]\n[Result "0-1"]\n1. e4 e5 2. Nf3 Nc6 3. Bb5 a6 4. Bxc6 dxc6 5. Nxe5 Qd4 6. Nf3 Qxe4+ 7. Qe2 Qxe2# 0-1')
assert_equal(game_to_pgn(test_library[0]),test_pgn)

add_description = ("Add moves to your games according to Algebraic Notation.\n"
                  "If you unsure of how the record a move, visit this website:\n"
                  "https://www.chess.com/terms/chess-notation\n"
                   "If you only need to record the first move, type '...' in the second move to add it.")
                
    
    
@route
def index(state: State) -> Page:
    '''
    Displays the application's home page.

    Args:
        state (State): The current website state.

    Returns:
        Page: The home page.
    '''
    return Page(state, [
        "Home\n", 
        Button("Library", "game_library"),
        Button("New Game", "new_game")
    ])

assert_equal(index(test_state),Page(test_state, [
        "Home\n", 
        Button("Library", "game_library"),
        Button("New Game", "new_game")
    ]))




@route
def back(state: State, page: str) -> Page:
    '''
    Returns the user to a previous page.

    Args:
        state (State): The current website state.
        page (str): The page to return to.

    Returns:
        Page: The selected page.
    '''
    if page == "home":
        return index(state)
    else:
        return game_library(state)
    
assert_equal(back(test_state,"home"),index(test_state))

@route
def new_game(state: State) -> Page:
    '''
    Displays the form used to create
    a new chess game.

    Args:
        state (State): The current website state.

    Returns:
        Page: The new game setup page.
    '''
    return Page(state, [
        "New Game\n",
        "Opponent's name:", TextBox("name"), Button("Back", "back", Argument("page","home")), "\n",
        "Date:", DateInput("date","1111-11-11"), "\n",
        "Piece Color:", RadioButtonGroup("color",["White","Black"],"White"), Button("Next","update_prerequisite")
    ])

assert_equal(new_game(test_state),Page(test_state,[
        "New Game\n",
        "Opponent's name:", TextBox("name"), Button("Back", "back", Argument("page","home")), "\n",
        "Date:", DateInput("date","1111-11-11"), "\n",
        "Piece Color:", RadioButtonGroup("color",["White","Black"],"White"), Button("Next","update_prerequisite")
    ]))

@route
def update_prerequisite(state: State, name: str, date: str, color: str) -> Page:
    '''
    Creates a game using the information
    entered by the user.

    Args:
        state (State): The current website state.
        name (str): The opponent's name.
        date (str): The game date.
        color (str): The player's color.

    Returns:
        Page: The move entry page.
    '''
    temp_game = Game(name,[],True,"","",date)
    if color == "Black":
        temp_game.is_white = False    
    state.current_game = temp_game
    return add_move(state)

    
@route
def add_move(state: State) -> Page:
    '''
    Displays the page used to enter
    chess moves.

    Args:
        state (State): The current website state.

    Returns:
        Page: The move entry page.
    '''
    if state.current_game.is_white:
        first = "Your Move: "
        second = "Opponent Move: "
    else:
        second = "Your Move: "
        first = "Opponent Move: "
    return Page(state, [add_description, "\n",
        "Moves:\n", 
        str(list_moves(state.current_game.moves)), Button("Back", "back", Argument("page","home")), "\n",
        first, TextBox("first_move"), Button("Add","update_moves"), "\n",
        second, TextBox("second_move"), Button("Stop Inputting","declare_result")
        ])

assert_equal(update_prerequisite(test_state, "Patrick", "2020-10-10", "White"), add_move(test_state))

assert_equal(add_move(test_state), Page(test_state,[add_description, "\n",
        "Moves:\n", 
        str(list_moves(test_state.current_game.moves)), Button("Back", "back", Argument("page","home")), "\n",
        "Your Move: ", TextBox("first_move"), Button("Add","update_moves"), "\n",
        "Opponent Move: ", TextBox("second_move"), Button("Stop Inputting","declare_result")
        ] ))

    
@route
def update_moves(state: State, first_move: str, second_move: str) -> Page:
    '''
    Validates and stores a new
    entered turn of moves.

    Args:
        state (State): The current website state.
        first_move (str): The first move entered.
        second_move (str): The second move entered.

    Returns:
        Page: The updated move page or
            an error page.
    '''
    if legal_notation(first_move.strip()) and legal_notation(second_move.strip()) and first_move.strip() != "...":
        if second_move.strip() == "...":
            second_move = ""
        combined_move = first_move.strip() + "|" + second_move.strip()
        state.current_game.moves.append(combined_move)
        return add_move(state)
    else:
        return Page(state,["Invalid Notation, Try Again", Button("Ok","add_move")])

assert_equal(update_moves(test_state, "e5", "e6"),add_move(test_state))

@route
def declare_result(state: State) -> Page:
    '''
    Displays options for selecting
    a game result.

    Args:
        state (State): The current website state.

    Returns:
        Page: The result selection page.
    '''
    return Page(state, [
        "Game Outcome: " , RadioButtonGroup("outcome",["Win","Loss","Draw", "Incomplete"],"Win"), "\n",
        "Reasoning: ", SelectBox("reason", ["Checkmate","Timeout","Resignation","Abandonment",
                                            "Stalemate", "Insufficient Material","Three-Fold Repetition",
                                            "50/75 Move Rule", "Mutual Agreement"]), "\n",
        Button("Finish","add_library")
        ])

assert_equal(declare_result(test_state),Page(test_state, [
        "Game Outcome: " , RadioButtonGroup("outcome",["Win","Loss","Draw", "Incomplete"],"Win"), "\n",
        "Reasoning: ", SelectBox("reason", ["Checkmate","Timeout","Resignation","Abandonment",
                                            "Stalemate", "Insufficient Material","Three-Fold Repetition",
                                            "50/75 Move Rule", "Mutual Agreement"]), "\n",
        Button("Finish","add_library")
        ]))

@route
def add_library(state:State, outcome: str, reason: str) -> Page:
    '''
    Displays the game library page and
    allows games to be searched and sorted.

   
    Args:
        state (State): The current website state.
        outcome (str): The game's outcome.
        reason (str): The reason for the outcome.

    Returns:
        Page: The home page.
    '''
    state.current_game.results = outcome
    state.current_game.result_factor = reason
    state.library.append(state.current_game)
    return index(state)

assert_equal(add_library(test_state,"Win","Checkmate"), index(test_state))

@route
def game_library(state: State) -> Page:
    '''
    Displays all stored games and
    available search options.

    Args:
        state (State): The current website state.

    Returns:
        Page: The game library page.
    '''
    organized_library = sort_games(state.sort_option,filter_games(state.search_term,state.search_type,state.library))
    game_buttons = []
    for game_index, game in enumerate(organized_library):
        game_buttons.append(Button(game.opponent, "library_select",Argument("selected_index", game_index)))
    return Page(state,
           ["Search Term:", TextBox("term",state.search_term),
            SelectBox("type",["Opponent", "Date","General Outcome"],state.search_type),
          Button("Search", "update_sorting",Argument("choice","search")), "\n",
           "Filter By: ", SelectBox("sort",["Latest","Earliest", "Num. of Moves", "Opponent"],
                                    state.sort_option), Button("Stats","library_stats"),
            Button("Reset Search Options","update_sorting",Argument("choice","reset")), "\n",
           Button("Back", "back", Argument("page","home")), "\n"]
           + game_buttons)
test_library = [
    Game(
        opponent="Alice",
        moves=["e4|e5", "Nf3|Nc6", "Bb5|a6", "Bxc6|dxc6", "Nxe5|Qd4", "Nf3|Qxe4+", "Qe2|Qxe2#"],
        is_white=False,
        results="Win",
        result_factor="Checkmate",
        date="2026-11-15"
    ),
    Game(
        opponent="Bob",
        moves=["d4|Nf6", "c4|g6", "Nc3|Bg7", "e4|d6", "Nf3|O-O", "Be2|e5"],
        is_white=False,
        results="Loss",
        result_factor="Timeout",
        date="2026-11-14"
    ),
    Game(
        opponent="Charlie",
        moves=["e4|c5", "Nf3|d6", "d4|cxd4", "Nxd4|Nf6", "Nc3|a6"],
        is_white=True,
        results="Draw",
        result_factor="Stalemate",
        date="2026-11-12"
    ),
    Game(
        opponent="Patrick",
        moves=["e4|e5", "O-O-O|d6", "d4|"],
        is_white=False,
        results="Incomplete",
        result_factor="Abandonment",
        date="2006-01-02"
    )
]
library_test_state = State(test_library,test_library[0],"Pat","Opponent","Latest")
assert_equal(game_library(library_test_state),Page(library_test_state,
           ["Search Term:", TextBox("term",library_test_state.search_term),
            SelectBox("type",["Opponent", "Date","General Outcome"],library_test_state.search_type),
          Button("Search", "update_sorting",Argument("choice","search")), "\n",
           "Filter By: ", SelectBox("sort",["Latest","Earliest", "Num. of Moves", "Opponent"],
                                    library_test_state.sort_option), Button("Stats","library_stats"),
            Button("Reset Search Options","update_sorting",Argument("choice","reset")), "\n",
           Button("Back", "back", Argument("page","home")), "\n"]
           + [Button("Patrick", "library_select",Argument("selected_index", 0))
    
              ]))       
        
    
@route
def update_sorting(state: State, term: str, type: str, sort: str, choice: str) -> Page:
    '''
    Updates library search and
    sorting preferences.

    Args:
        state (State): The current website state.
        term (str): The search term.
        type (str): The search category.
        sort (str): The sorting option.
        choice (str): The selected action.

    Returns:
        Page: The updated library page.
    '''
    if choice == "search":
        state.sort_option = sort
        state.search_term = term
        state.search_type = type
    else:
        state.sort_option = ""
        state.search_term = ""
        state.search_type = ""
    return game_library(state)

assert_equal(update_sorting(test_state, "Pat","Opponent","Latest","search"),game_library(test_state))

@route
def library_select(state: State, selected_index: int) -> Page:
    '''
    Displays information about
    a selected game.

    Args:
        state (State): The current website state.
        selected_index (int): The game's index.

    Returns:
        Page: The selected game's details page.
    '''
    organized_library = sort_games(state.sort_option,filter_games(state.search_term,state.search_type,state.library))
    state.current_game = organized_library[selected_index]
    game_select = state.current_game
    color = "Black"
    if game_select.is_white:
        color = "White"
    game_pgn = game_to_pgn(game_select)
    return Page(state,[Button("Back", "back", Argument("page","library")),
                       Button("Delete Game", "delete_game", Argument("index", selected_index)), "\n",
                       "\n",
                       "PGN download for online analysis", "\n",
                       "(Won't work if erroneous or illegal moves were inputted):", "\n",
                       Download("PGN download (.txt)", str(game_select.opponent+"|"+game_select.date), game_pgn),
                       "\n",
                       "\n",
                       "Opponent: ", game_select.opponent, "\n",
                       "Date: ", game_select.date, "\n",
                       "Color:", color, "\n",
                       "Outcome: ", game_select.results, "---", game_select.result_factor, "\n",
                       "Moves:", "\n",
                       str(list_moves(game_select.moves))
                          ])

library_select_state = State(
    test_library,
    test_library[0],
    "",
    "Opponent",
    "Latest"
)

assert_equal(
    library_select(library_select_state, 0),
    Page(
        library_select_state,
        [Button("Back", "back", Argument("page","library")),
         Button("Delete Game", "delete_game", Argument("index", 0)), "\n",
         "\n",
         "PGN download for online analysis", "\n",
         "(Won't work if erroneous or illegal moves were inputted):", "\n",
         Download(
             "PGN download (.txt)",
             "Alice|2026-11-15",
             game_to_pgn(test_library[0])
         ),
         "\n",
         "\n",
         "Opponent: ", "Alice", "\n",
         "Date: ", "2026-11-15", "\n",
         "Color:", "Black", "\n",
         "Outcome: ", "Win", "---", "Checkmate", "\n",
         "Moves:", "\n",
         str(list_moves(test_library[0].moves))
        ]
    )
)

@route
def delete_game(state: State, index: int) -> Page:
    '''
    Removes a game from the library.

    Args:
        state (State): The current website state.
        index (int): The game's index.

    Returns:
        Page: The updated library page.
    '''
    state.library.remove(state.library[index])
    return game_library(state)

assert_equal(test_state.library[0].opponent, "Alice")

@route
def library_stats(state: State)-> Page:
    '''
    Calculates and displays statistics
    about all recorded games.

    Args:
        state (State): The current website state.

    Returns:
        Page: The statistics page.
    '''
    total = len(state.library)
    if not total:
        return Page(state, ["No Games Played!", Button("Back","back", Argument("page","library"))])
    results = result_stats(state.library)
    wins = results[0]
    losses = results[1]
    draws = results[2]
    incompletes = results[3]
    if total - incompletes > 0: 
        win_percent = (100*wins)/(total-incompletes)
        loss_percent = (100*losses)/(total-incompletes)
        draw_percent = (100*draws)/(total-incompletes)
        incomplete_percent = (100*incompletes)/(total)
    else:
        win_percent = 0
        loss_percent = 0
        draw_percent = 0
        incomplete_percent = 100
    colors_played = color_played(state.library)
    total_played_white = colors_played[0]
    total_played_black = colors_played[1]
    games_completed = completed_games(state.library)
    completed_colors = color_played(games_completed)
    completed_white = completed_colors[0]
    completed_black = completed_colors[1]
    white_percent = (100*total_played_white)/(total)
    black_percent = (100*total_played_black)/(total)
    white_wins = 0
    black_wins = 0
    for game in games_completed:
        if game.results == "Win":
            if game.is_white:
                white_wins += 1
            else:
                black_wins += 1
    if completed_white:
        white_wins_percent = (white_wins * 100)/ completed_white
    else:
        white_wins_percent = 0
    if completed_black:
        black_wins_percent = (black_wins * 100)/ completed_black
    else:
        black_wins_percent = 0
    return Page(state,[Button("Back", "back", Argument("page","library")), "\n",
                       "Total Games: ", total, "\n",
                       "Completed Games: ", total - incompletes, "\n",
                       "Incomplete Games: ", incompletes, " (" + str(incomplete_percent) + "%)", "\n",
                       "Wins: ", wins, " (" + str(win_percent) + "%)", "\n",
                       "Losses: ", losses, " (" + str(loss_percent) + "%)", "\n",
                       "Draws: ", draws, " (" + str(draw_percent) + "%)", "\n",
                       "White played: ", total_played_white, " (" + str(white_percent) + "%)", "\n",
                       "Black played: ", total_played_black, " (" + str(black_percent) + "%)", "\n",
                       "White wins: ", white_wins, " (" + str(white_wins_percent) + "%)", "\n",
                       "Black wins: ", black_wins, " (" + str(black_wins_percent) + "%)", "\n",
                       ])

stats_state = State(
    test_library,
    test_library[0],
    "",
    "Opponent",
    "Latest"
)

assert_equal(
    library_stats(stats_state),
    Page(
        stats_state,
        [Button("Back", "back", Argument("page","library")), "\n",
         "Total Games: ", 4, "\n",
         "Completed Games: ", 3, "\n",
         "Incomplete Games: ", 1, " (25.0%)", "\n",
         "Wins: ", 1, " (33.333333333333336%)", "\n",
         "Losses: ", 1, " (33.333333333333336%)", "\n",
         "Draws: ", 1, " (33.333333333333336%)", "\n",
         "White played: ", 1, " (25.0%)", "\n",
         "Black played: ", 3, " (75.0%)", "\n",
         "White wins: ", 0, " (0.0%)", "\n",
         "Black wins: ", 1, " (50.0%)", "\n"]
    )
)    
    
    



start_server(State([],Game("",[],True,"","",""),"","",""))
