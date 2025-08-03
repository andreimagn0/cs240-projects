#include <stdio.h>

void print_board(char board[3][3]);
int win_conditionX(char board[3][3]);
void game_start(char board[3][3], char player);

int main() {
    int game = 1;
    char game_board[3][3] = {
        {' ', ' ', ' '},
        {' ', ' ', ' '},
        {' ', ' ', ' '}
    };

    char player = 'X';

    while (game == 1) {
        print_board(game_board); 
        game_start(game_board, player);   

        // Check win condition
        if (win_conditionX(game_board) == 1) {
            print_board(game_board);
            printf("X wins!\n");
            game = 0; 
        }
        else {
            player = (player == 'X') ? 'O' : 'X';
        }
    }

    return 0;
}

// Function to print the board
void print_board(char board[3][3]) {
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            printf("[%c]", board[i][j]);
        }
        printf("\n");
    }
}

// Check if X wins
int win_conditionX(char board[3][3]) {
    for (int i = 0; i < 3; i++) {
        if (board[i][0] == 'X' && board[i][1] == 'X' && board[i][2] == 'X') return 1; // Row win
        if (board[0][i] == 'X' && board[1][i] == 'X' && board[2][i] == 'X') return 1; // Column win
    }
    if (board[0][0] == 'X' && board[1][1] == 'X' && board[2][2] == 'X') return 1; // Diagonal win
    if (board[0][2] == 'X' && board[1][1] == 'X' && board[2][0] == 'X') return 1; // Other diagonal
    return 0;
}

void game_start(char board[3][3], char player) {
    int row, col;
    int valid_input;

    do {
        printf("Enter a row (1-3): ");
        valid_input = scanf("%d", &row);
        while (getchar() != '\n'); 

        if (valid_input != 1 || row < 1 || row > 3) {
            printf("Invalid row. Try again.\n");
        }
    } while (valid_input != 1 || row < 1 || row > 3);

    do {
        printf("Enter a column (1-3): ");
        valid_input = scanf("%d", &col);
        while (getchar() != '\n');

        if (valid_input != 1 || col < 1 || col > 3) {
            printf("Invalid column. Try again.\n");
        }
    } while (valid_input != 1 || col < 1 || col > 3);

    row -= 1;
    col -= 1;

    if (board[row][col] != ' ') {
        printf("That spot is already taken! Try again.\n");
        game_start(board, player); 
    } else {
        board[row][col] = player; 
    }
}