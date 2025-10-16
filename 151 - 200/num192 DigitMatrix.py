"""Digit Matrix Script"""
import math
def digit():
    """Digit Matrix"""
    digit_list_st = ""
    digit_list_sym = ""
    digit_list_nd = ""
    sym = {"    *        *      *****      *        *    " : "+"
           , "                    *****                    " : "-"
           , "  *   *     * *       *       * *     *   *  " : "*"
           , "    *               *****               *    " : "/"}
    num = {"    *    *    *    *    *" : 1
           , "*****    *******    *****" : 2
           , "*****    ******    ******" : 3
           , "*   **   ******    *    *" : 4
           , "******    *****    ******" : 5
           , "******    ******   ******" : 6
           , "*****    *    *    *    *" : 7
           , "******   *******   ******" : 8
           , "******   ******    ******" : 9
           , "******   **   **   ******" : 0}
    for _ in range(5):
        digit_str = str(input())
        for i in range(19):
            if i <= 4:
                digit_list_st += digit_str[i]
            elif i <= 13:
                digit_list_sym += digit_str[i]
            else:
                digit_list_nd += digit_str[i]
    try:
        if sym[digit_list_sym] == "+":
            print(num[digit_list_st] + num[digit_list_nd])
        elif sym[digit_list_sym] == "-":
            print(num[digit_list_st] - num[digit_list_nd])
        elif sym[digit_list_sym] == "*":
            print(num[digit_list_st] * num[digit_list_nd])
        elif sym[digit_list_sym] == "/":
            print(math.ceil(num[digit_list_st] / num[digit_list_nd]))
    except ZeroDivisionError:
        print("Error")
digit()
