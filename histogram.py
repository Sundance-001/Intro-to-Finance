# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 12:14:13 2025

@author: gh
"""

#Histograms 
import numpy as np
import matplotlib.pyplot as plt
y = np.random.standard_normal((1000,2))
plt.hist(y, bins = 25, stacked = True)
plt.title('Histogram')
plt.xlabel('X values')
plt.ylabel('Y labels')