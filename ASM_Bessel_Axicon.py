# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 09:43:44 2025

@author: ecali
"""

# -*- coding: utf-8 -*-
"""
Created on Thu Apr 10 15:26:44 2025

@author: ecali
"""


import numpy as np
import matplotlib.pyplot as plt
import math
from math import pi
import scipy.special as sp
import cProfile
import finufft
from mpl_toolkits.axes_grid1 import make_axes_locatable
from numpy import genfromtxt
from scipy.io import loadmat

#%% Parameters

#Units
m=1.0
cm=1e-2*m
mm=1e-3*m
um=1e-6*m
nm=1e-9*m

#Refractive index
n=1.458
n0=1

#Geometry
L=5*mm
#Beam parameters
w0=2*mm                                
wavelength=1030*nm
k=2*np.pi/wavelength

#Number of samples
N=4096

#Axicon Parameters
apex=176                                     #2 degree axicon!
apex=np.deg2rad(apex)      
axi=(np.pi-apex)/2
cosapex=np.cos(apex/2)
a_0=np.arcsin((n/n0)*cosapex)+(apex-np.pi)/2
asin=n*cosapex-axi
         
ax_phase=k*(n-n0)*axi  #Axicon phase shift for small angles, for general case use ax_phase=k*(n-n0)*np.tan(axi)     


#%% Numerical Grids
dx=2*L/N
#x=np.linspace(-L,L,N) 
x=-L+np.arange(0,N)*dx 
X,Y=np.meshgrid(x,x)
R=np.sqrt(X**2+Y**2)
theta = np.arctan2(Y, X)  # To calculate the beam phase if necessary



#Frequency space grid
fx=np.fft.fftshift(np.fft.fftfreq(N, d=dx))
freqx,freqy = np.meshgrid(fx, fx)

#Physical extent for plots    
extent_s=[x[0]/mm,(x[-1]+dx)/mm,x[0]/mm,(x[-1]+dx)/mm]

#%% Angular Spectrum functions

def transfer_function(wavelength,freqx,freqy,z):
    arg=(2*math.pi)**2*((1./wavelength)**2-freqx**2-freqy**2)
    tmp=np.sqrt(np.abs(arg))
    kz=np.where(arg>=0,tmp,1j*tmp)    # Alternative: kz=np.where(arg>=0,tmp,0)   1j*tmp accounts for the evanescent waves, in most cases can be neglected.
    H = np.exp(1j*kz*z)
    return H

def propagated_field(H,Uz):
    H=np.fft.fftshift(H)
    A0=np.fft.fft2(np.fft.fftshift(Uz))
    Az=A0*H
    Uz=np.fft.ifftshift(np.fft.ifft2(Az))
    return Uz


def normalize_array(arr):
    norm_arr = (arr - np.min(arr)) / (np.max(arr) - np.min(arr))
    return norm_arr

#%%Input Gaussian Beam

U0=np.exp(-(X**2+Y**2)/(w0)**2)   #R**2
I0=np.abs(U0)**2
#%% Apply Axicon phase to the input beam





U_axi=U0*np.exp(-1j*ax_phase*R)
I_axi=np.abs(U_axi)**2

#%% Propagation to an observation plane at z

z=150*mm

H=transfer_function(wavelength,freqx,freqy,z)
U_z=propagated_field(H,U_axi)
I_z=np.abs(U_z)**2

#%% Bessel_Beam_Non_Reimaged_Projected

#Plot parameters, you can put this at the beginning the code to have all the plots follow the same format.
plt.rcParams.update({'font.size': 18})
plt.rc('legend', fontsize=18)    # fontsize of the x and y labels
plt.rcParams['lines.linewidth'] = 2.5
plt.rcParams['axes.linewidth'] = 2
plt.rc('axes', labelsize=18)    # fontsize of the x and y labels
plt.rcParams["figure.figsize"] = (10,10)
plt.rcParams.update({'figure.autolayout': True})



fig = plt.figure(figsize=(10, 10))
ax = plt.gca()
im = ax.imshow(I_z, interpolation='spline36', aspect=1.0,extent=extent_s, cmap='hot')

zoom_factor =0.10

# Compute new limits
x_center = (x[0]/mm + (x[-1]+dx)/mm) / 2
y_center = (x[0]/mm + (x[-1]+dx)/mm) / 2
x_range = ((x[-1]+dx)/mm - x[0]/mm) * zoom_factor / 2
y_range = ((x[-1]+dx)/mm - x[0]/mm) * zoom_factor / 2
# Apply zoom
ax.set_xlim(x_center - x_range, x_center + x_range)
ax.set_ylim(y_center - y_range, y_center + y_range)
plt.xlabel('x (mm)');plt.ylabel('y (mm)')


#Slice to obtain transverse profile
divider = make_axes_locatable(ax)
caxl = divider.append_axes("bottom", size=2.0, pad=0.8) 
x_scaled = x / mm

projl, = caxl.plot(x_scaled, I_z[I_z.shape[0] // 2, :],color = 'blue')

caxl.set_xlim(x_center - x_range, x_center + x_range)
caxl.set_xlabel('x (mm)')
caxl.set_ylabel('I (a.u.)')
plt.tight_layout()
plt.show()




#%%  Intensity plot for the whole trajectory

z_i=0*mm
z_f=290*mm

nz=60 #Number of slices in z ###This can be slow, 60 is enought to get a decent plot. But 30 should be good if you want quick results.
zprofile = np.zeros((nz,N))
z_values=np.linspace(z_i,z_f,nz)

#%%
for i,z in enumerate(z_values):
        H=transfer_function(wavelength,freqx,freqy,z_values[i])
        U_z=propagated_field(H,U_axi)
        I_z=np.abs(U_z)**2
        zprofile[i,:]=I_z[:,int(N/2)]

        # Print progress 
        if (i + 1) % max(1, nz // 10) == 0 or i == nz - 1:
            print(f"Progress: {100 * (i + 1) / nz:.1f}%")

#%%
profile=zprofile.transpose()
iprofile=profile[int(N/2),:]  #Slice


#%% Bessel_Beam_NonReimaged
plt.rcParams.update({'font.size': 18})
plt.rc('legend', fontsize=18)    # fontsize of the x and y labels
plt.rcParams['lines.linewidth'] = 2.5
plt.rcParams['axes.linewidth'] = 2
plt.rc('axes', labelsize=18)    # fontsize of the x and y labels
plt.rcParams["figure.figsize"] = (10,10)
plt.rcParams.update({'figure.autolayout': True})

fig = plt.figure(figsize=(10, 10))
ax = plt.gca()
im = ax.imshow(profile,interpolation='spline36',aspect='auto',cmap='turbo',extent=[(z_i-z_i)/mm,(z_f-z_i)/mm,-L/mm,L/mm])
ax.set_ylim(-1,1)
ax.set_xlabel('z (mm)')
ax.set_ylabel('r (mm)')
divider = make_axes_locatable(ax)
caxl = divider.append_axes("bottom", size=1.0, pad=0.8) 

projl, = caxl.plot((z_values-z_i)/mm,iprofile,'red')
caxl.set_xlabel('z (mm)')
caxl.set_ylabel('I (a.u.)')
plt.tight_layout()
plt.show()

















