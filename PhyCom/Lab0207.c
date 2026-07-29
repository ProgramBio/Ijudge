#include <stdio.h>
int main(){
    char name[31];
	char surname[31];
	int id;
	int day, month, year;
	float gpa;
	
	scanf("%s", name);
	scanf("%s", surname);
	scanf("%d", &id);
	scanf("%d/%d/%d", &day, &month, &year);
	scanf("%f", &gpa);

	printf("Fullname: %s %s\n", name, surname);
	printf("ID: %d\n", id);
	printf("DOB: %02d-%02d-%04d\n", day, month, year);
	printf("GPA: %.2f\n", gpa);

	return 0;
}