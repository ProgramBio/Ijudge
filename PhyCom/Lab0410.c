#include <stdio.h>
#include <math.h>

int main() {
    int start, end;
    scanf("%d %d", &start, &end);

    if (start == end) {
        printf("0.00\n");
        return 0;
    }

    double heights[7] = {0.0, 0.0, 6.0, 10.0, 14.0, 18.0, 22.0};
    
    double total_distance = heights[start] - heights[end];
    if (total_distance < 0) {
        total_distance = -total_distance;
    }

    double v = 1.5;
    double a = 0.5;

    double t_accel = v / a;
    double s_accel = (v * v) / (2.0 * a);
    
    double s_cruise = total_distance - (2.0 * s_accel);
    double t_cruise = s_cruise / v;
    
    double t_total = t_accel + t_cruise + t_accel;

    printf("%.2lf\n", t_total);

    return 0;
}