#include <stdio.h>

int main(){
	int d, h, m, s, sec, raw_sec;
	scanf("%d", &sec);
	
	raw_sec = sec;

	d = (int) sec / 86400;
	sec = sec % 86400;
	h = (int) sec / 3600;
	sec = sec % 3600;
	m = (int) sec / 60;
	sec = sec % 60;
	s = sec;

	printf("%d s = %d d %d h %d m %d s", raw_sec, d, h, m, s);


	return 0;
}