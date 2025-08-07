# scatter plot
import numpy as np
import matplotlib.pyplot as plt
y = np.random.standard_normal((1000,2))
fig, ax1 = plt.subplots()
ax1.set(xlabel = 'x_values', ylabel = 't-valure', title= 'scatter plot')
ax1.plot(y[:,0], y[:,1], 'ro')
plt.show() 