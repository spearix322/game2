err(W('q1','yes'));boom(W('q1','ninety'));pop(W('q2','can',1));[(key(W('q3','yes',k)+.06),pop(W('q3','yes',k)+.08)) for k in range(4)];boom(W('q4','delete'));key(W('q5','yes')+.06);pop(W('q5','yes')+.08);[err(W('q5','no',k)) for k in range(3)];alarm(W('q5','no'),ts('r1')-.3);boom(W('q6','scary'))
typing(W('r1','/permissions'),11,.7);[ding(W('r1','like')+.2*k,1046+130*k,1568+190*k) for k in range(3)]
typing(W('r2','/fewer-permission-prompts'),22,1.1);[pop(W('r2',"i'll")+.18*k) for k in range(3)];[ding(W('r2','safe')+.15*k,1046+130*k,1568+190*k) for k in range(3)]
[err(W('r3','block')+.25*k) for k in range(3)];boom(W('r3','deny'));boom(ts('r3m')+.2);ding(ts('r3m')+.25,880,1320)
key(W('r4','press')+.45);ding(W('r4','press')+.62);pop(W('r4','stop'));pop(W('r4','stop')+.2);pop(W('y2','please'))
