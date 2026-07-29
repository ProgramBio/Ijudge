def longest_common_substring(s1, s2):
    m, n = len(s1), len(s2)
    
    # dp[i][j] = ความยาว common substring ที่ลงท้ายด้วย s1[i-1] และ s2[j-1]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    best = 0
    end_idx = 0  # ตำแหน่งสุดท้ายของ substring ใน s1

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1   # ต่อจากตัวก่อนหน้า
                if dp[i][j] > best:
                    best = dp[i][j]
                    end_idx = i
            else:
                dp[i][j] = 0                   # ไม่ตรง รีเซ็ตเป็น 0

    result = s1[end_idx - best : end_idx]
    return best, result

s1 = input()
s2 = input()
length, sub = longest_common_substring(s1, s2)
print(f"Longest common substring: '{sub}' length: {length}")

def lcs(s1, s2):
    length = len(s1)
    

s1 = str(input())
s2 = str(input())
lcs(s1, s2)