#include <stdio.h>

int main(){
	int num, first, last;
	scanf("%d", &num);

	first = num / 1000;
	last = num % 1000;

	printf("%d%d", last, first);

	return 0;
}