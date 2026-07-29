#include <stdio.h>

int main(){
	double mile = 1.60934, input, kph;
	scanf("%lf", &input);
	kph = mile * input;
	printf("%.2lf", kph);

	return 0;
}