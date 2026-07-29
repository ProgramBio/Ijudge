#include <stdio.h>
#include <math.h>

int main(){
	double num1, num2, num3;
	scanf("%lf", &num1);
	scanf("%lf", &num2);

	num3 = pow(((num1 * num1) + (num2 * num2)), 0.5);
	printf("%.2lf", num3);

	return 0;
}