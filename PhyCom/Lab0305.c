#include <stdio.h>

int main() {
    double width, length, perimeter;
    
    // รับค่าความกว้างและความยาว
    scanf("%lf", &width);
    scanf("%lf", &length);
    
    // คำนวณความยาวรอบรูป P = 2 * (กว้าง + ยาว)
    perimeter = 2.0 * (width + length);
    
    // แสดงผลลัพธ์ทศนิยม 4 ตำแหน่ง
    printf("Perimeter of rectangle = %.4f units\n", perimeter);
    
    return 0;
}