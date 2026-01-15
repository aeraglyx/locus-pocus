import pandas
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import numpy as np


def fit_fn(x, a, b, c, d, e, f, g):
    return a/x/x/x + b/x/x + c/x + d + e*x + f*x*x + g*x*x*x


def print_list(values):
    print(", ".join([f"{x:.5e}" for x in values]))


# http://www.vendian.org/mncharity/dir3/blackbody/UnstableURLs/bbr_color.html
file = "./input/blackbody_02deg.csv"
data = pandas.read_csv(file, sep=" ", skipinitialspace=True)
data = data[data["temp"] <= 20000]

temp = data["temp"]
x = data["x"]
y = data["y"]

# sigma is something like 1 / weight
# so passing x to more or less simulate a mired scale
popt_x, pcov_x = curve_fit(fit_fn, temp, x, sigma=temp)
popt_y, pcov_y = curve_fit(fit_fn, fit_fn(temp, *popt_x), y, sigma=temp)

perr_x = np.sqrt(np.diag(pcov_x))
perr_y = np.sqrt(np.diag(pcov_y))

t_val_x = popt_x / perr_x
t_val_y = popt_y / perr_y

print("\ncoeffs:")
print_list(popt_x)
print_list(popt_y)

print("\nt values:")
print_list(t_val_x)
print_list(t_val_y)

x_pred = fit_fn(temp, *popt_x)
y_pred = fit_fn(x_pred, *popt_y)


plt.style.use("dark_background")
fig, ax = plt.subplots(2, height_ratios=(2, 1))
fig.set_size_inches(8, 8)

ax[0].plot(temp, x_pred, color="r", label="x")
ax[0].plot(temp, y_pred, color="g", label="y")
ax[0].set_xscale("log")
ax[0].set_ylabel("Chromaticity Value", rotation=-90, labelpad=15)
ax[0].yaxis.set_label_position("right")
ax[0].legend(loc="upper right", borderaxespad=1)

ax[1].plot(temp, x_pred - x, color="r", label="x")
ax[1].plot(temp, y_pred - y, color="g", label="y")
ax[1].set_xscale("log")
ax[1].set_ylim(-0.001, 0.001)
ax[1].set_xlabel("Temperature [K]")
ax[1].set_ylabel("Chromaticity Error", rotation=-90, labelpad=15)
ax[1].yaxis.set_label_position("right")

# plt.savefig("plot.jpg")
plt.show()
