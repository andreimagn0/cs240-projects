#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>
#include <ctype.h>



#define SIZE 13
#define MAX 21

int isAce_player = 0;
int isAce_dealer = 0;
const char *deck[SIZE] = {"2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"};

const char *player_hand[10]; // Player's hand
int player_size = 0;

const char *dealer_hand[10]; // Dealer's hand

int dealer_size = 0; 

const char *draw_card();
void draw_card_to_hand(const char *hand[], int *hand_size, int isDealer);
int get_card_value(const char *card);
int calculate_total(const char *hand[], int hand_size);
void adjust_aces(int *total, int *ace_count);
void game_start();
void print_hand(const char *hand[], int hand_size, const char *who);
int dealer_func();
int player_func();


const char *draw_card() { //draw card method
    return deck[rand() % SIZE];
}


void draw_card_to_hand(const char *hand[], int *hand_size, int isDealer) { //dynamically updates the hands
    if (*hand_size < 10) {
        hand[*hand_size] = draw_card();
        (*hand_size)++;

        if (!isDealer && *hand_size > 2) { 
            print_hand(hand, *hand_size, "Player");
        }
    } else {
        printf("Cannot draw more cards! Hand is full.\n");
    }
}



int get_card_value(const char *card) { //uses string comparison to check for the cards and returns their coresponding values
    if (strcmp(card, "A") == 0) {
        return 11; 
    } else if (strcmp(card, "K") == 0 || strcmp(card, "Q") == 0 || strcmp(card, "J") == 0) {
        return 10;
    } else {
        return atoi(card); 
    }
}

void adjust_aces(int *total, int *ace_count) { //special method for aces
    while (*total > MAX && *ace_count > 0) {
        *total -= 10; 
        (*ace_count)--;
    }
}

int calculate_total(const char *hand[], int hand_size) { //calculates the total for the hands
    int total = 0;
    int ace_count = 0;

    for (int i = 0; i < hand_size; i++) {
        int value = get_card_value(hand[i]);
        total += value;

        if (value == 11) {
            ace_count++; 
        }
    }

    adjust_aces(&total, &ace_count);
    return total;
}

int player_func() { //method for player turn
    int c;
    while (1) {
        char input;
        printf("Hit (H), Stay (S)\n");
        scanf(" %c", &input);
        input = tolower(input);

        if (input != 'h' && input != 's') {
            printf("Try again.\n");
            while ((c = getchar()) != '\n' && c != EOF);
            continue;
        }

        if (input == 's') {
            printf("You chose to stay. Dealer's turn.\n");
            return 0;
        } else if (input == 'h') {
            draw_card_to_hand(player_hand, &player_size, 0); 
            int player_total = calculate_total(player_hand, player_size);
            if (player_total > MAX) {
                printf("YOU BUST. DEALER WINS.\n");
                exit(0);
            } else if (player_total == MAX) {
                printf("Dealer Turn.\n");
                return 0;
            }
        }
    }
}

int dealer_func() { //method for dealer turn
    int dealer_total = calculate_total(dealer_hand, dealer_size);
    while (dealer_total < 17) {
        draw_card_to_hand(dealer_hand, &dealer_size, 1);
        dealer_total = calculate_total(dealer_hand, dealer_size);
    }
    if (dealer_total > MAX) {
        print_hand(player_hand, player_size, "Player");
        print_hand(dealer_hand, dealer_size, "Dealer");
        printf("DEALER BUST. YOU WIN!\n");
        exit(0);
    }
    else if (dealer_total == calculate_total(player_hand, player_size)) {
        print_hand(player_hand, player_size, "Player");
        print_hand(dealer_hand, dealer_size, "Dealer");
        printf("PUSH!\n");
        exit(0);
    }
    else if (dealer_total > calculate_total(player_hand, player_size)) {
        print_hand(player_hand, player_size, "Player");
        print_hand(dealer_hand, dealer_size, "Dealer");       
        printf("DEALER WINS!\n");
        exit(0);
    } else {
        print_hand(player_hand, player_size, "Player");
        print_hand(dealer_hand, dealer_size, "Dealer");       
        printf("YOU WIN!\n");
        exit(0);
    }
    return 1;
}

void print_hand(const char *hand[], int hand_size, const char *who) { //prints the hands
    printf("%s's Hand: ", who);
    for (int i = 0; i < hand_size; i++) {
        printf("%s ", hand[i]);
    }
    printf("\n");
}


void game_start() { //call to start game
    player_size = dealer_size = 0; 

    draw_card_to_hand(player_hand, &player_size, 0); 
    draw_card_to_hand(player_hand, &player_size, 0); 
    draw_card_to_hand(dealer_hand, &dealer_size, 1); 
    draw_card_to_hand(dealer_hand, &dealer_size, 1); 

    print_hand(player_hand, player_size, "Player");
    printf("Dealer's Hand: %s []\n",dealer_hand[0]);

    while (player_func() != 0);
    dealer_func();
}

int main() {
    srand(time(NULL)); 
    game_start(); 
    return 0;
}
