# 作者:octopus
# 2025年11月03日20时31分43秒
# 315699056@qq.com
from collections import deque

q = deque(["Octopus","zyh","jhw"])
q.append("new_person")
pop=q.popleft()
print(q,pop)