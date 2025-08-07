# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 11:49:22 2025

@author: Sundance
"""
import numpy as np
import matplotlib.pyplot as plt
# with a third data set 
fig, ax = plt.subplots()

y= np.random.standard_normal((1000,2))
c = np.random.randint(0,10, len(y))
ax.set(xlabel = 'X-values', ylabel = 'y values', title = 'scatter plot')
ax.scatter(y[:,0], y[:, 1], c = c,cmap = 'terrain', marker = 'o')
plt.colorbar()


