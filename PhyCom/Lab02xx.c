#include <stdio.h>
int main(){
    char s1 [25];
    char s2 [25];
    char s3 [25];
    char s4 [25];
    scanf("%s %s %s %s", &s1, &s2, &s3, &s4);
    printf("String 1: %.3s\nString 2: %.4s\nString 3: %.5s\nString 4: %.6s", s1 ,s2, s3, s4);
    return 0;
}