#include <stdio.h>

int main(){
	double pi = 3.14159265359, v, r, h, price;
	scanf("%lf", &price);
	scanf("%lf", &r);
	scanf("%lf", &h);
	r = r/2.0;
	v = (pi * h) * (r * r);
	
	printf("Volume : %.2lfml\n", v);
	printf("Baht/ml : %.4lf\n", price / v);

	return 0;
}