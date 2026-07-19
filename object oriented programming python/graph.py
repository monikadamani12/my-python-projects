import numpy as np
import matplotlib.pyplot as plt
cvalues = [20.1, 20.8, 21.9, 22.5, 22.7, 22.3, 21.8, 21.2, 20.9, 20.1]
C=np.array(cvalues)
print("celcius Array :",C)
plt.plot(C, marker='o', color="orange")
plt.title("temperature trend")
plt.ylabel("celcuis")
plt.show()
