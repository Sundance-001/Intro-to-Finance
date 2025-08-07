# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 12:21:51 2025

@author: gh
"""

#Plotting a function
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import polygon
# function definition and limits
def func(x):
    return 0.5*np.exp(x)+ 1
a,b = 0.5, 1.5
x =  np.linspace(0,2)
y =  func(x)
Ix = np.linspace(a,b)
Iy = func(Ix)
verts = [a,0] + list(zip(Ix, Iy)) + [(b,0)]
# actual plotting
fig, ax = plt.subplots(figsize = 20)
ax.set(xlabel= '', ylabel = 'y', title = 'f(x)')
ax.plot(x,y, 'b', linewidth = 2)
ax.ylim(bottom = 0)
poly = polygon(verts, facecolor = '0.7', edgecolor = '0.5')
ax.add_patch(poly)
#plt.text(0.5 * (a + b), 1, r'$\int_a^b f(x)\mathrm{d}x$',
# horizontalalignment='center', fontsize=20)

    