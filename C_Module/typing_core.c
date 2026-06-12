#include <stdio.h>
#include <string.h>
#include <time.h>

int main() {
    char paragraph[] = "The quick brown fox jumps over the lazy dog";
    char input[200];
    time_t start, end;
    double time_taken;
    int correct = 0;

    printf("Type the following sentence:\n%s\n\n", paragraph);

    time(&start);  // start timer
    printf("Your input: ");
    fgets(input, sizeof(input), stdin);
    time(&end);    // end timer

    time_taken = difftime(end, start);

    // Accuracy calculation
    for(int i = 0; i < strlen(paragraph); i++) {
        if(input[i] == paragraph[i]) correct++;
    }
    double accuracy = ((double)correct / strlen(paragraph)) * 100;

    // WPM calculation
    int words = 0;
    for(int i = 0; i < strlen(input); i++)
        if(input[i] == ' ' || input[i] == '\n') words++;

    double wpm = words / (time_taken / 60);

    printf("\nTime: %.2f seconds\nAccuracy: %.2f%%\nWPM: %.2f\n", time_taken, accuracy, wpm);

    return 0;
}
