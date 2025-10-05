"""GCD_2"""
n_list = []
m_list = []
start_m = False

def gcn(n):
    """GCN_2 Script"""
    for i in range(1, int(n ** 0.5) * 13):
        if not n % i:
            if not start_m:
                n_list.append(i)
            else:
                m_list.append(i)
    
gcn(float(input()))
start_m = True
gcn(float(input()))
print(n_list, m_list)

mini = min(len(n_list), len(m_list))
for i in range(mini):
    print(n_list[i], m_list[i])
    for x in n