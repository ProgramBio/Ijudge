#include <stdio.h>

int main(){
	float h, kg, bmi;
	

	scanf("%f", &h);
	scanf("%f", &kg);

	h = h/100;
	bmi = (kg/(h*h));
	
	printf("%f", bmi);
	
	return 0;
}