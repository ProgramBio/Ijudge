"""Palindrome Script"""
def palindrome():
    """Palindrome Script"""
    def is_palindrome(t):
        if len(t) == 3 and t[0] == "0":
            return False
        return t == t[::-1]

    def format_time(h, m):
        if h < 10:
            return str(h) + ":" + (("0" + str(m)) if m < 10 else str(m))
        else:
            return str(h) + ":" + (("0" + str(m)) if m < 10 else str(m))

    def main():
        n = int(input())
        time = input()

        colon_pos = 0
        while colon_pos < len(time):
            if time[colon_pos] == ":":
                break
            colon_pos += 1

        hour = int(time[0:colon_pos])
        minute = int(time[colon_pos + 1:])

        found = 0
        while found < n:

            minute += 1
            if minute == 60:
                minute = 0
                hour += 1
            if hour == 24:
                hour = 0

            hstr = str(hour)
            mstr = "0" + str(minute) if minute < 10 else str(minute)
            combined = hstr + mstr

            if is_palindrome(combined):
                print(format_time(hour, minute))
                found += 1

    main()
palindrome()
