#include <stdio.h>

int main() {
    double price, percent;
    int qty;
    scanf("%lf", &price);
    scanf("%lf", &percent);
    scanf("%d", &qty);
    double discount_price = (price * qty) * ((100.0 - percent) / 100.0);
    int free_coats = qty / 3; 
    int paid_coats = qty - free_coats; 
    double b2g1_price = paid_coats * price;
    if (discount_price <= b2g1_price) {
        printf("Discount %.0lf%%\n", percent);
        printf("%.2lf\n", discount_price);
    } else {
        printf("Buy 2 Get 1\n");
        printf("%.2lf\n", b2g1_price);
    }

    return 0;
}