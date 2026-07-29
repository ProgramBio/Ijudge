#include <stdio.h>

int main(){
	float price, percentile, n;
	scanf("%f", &price);
	scanf("%f", &percentile);
	scanf("%f", &n);

	printf("%.2f", ((price * ((100 - percentile) / 100)) * n));

	return 0;
}