import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

t = np.linspace(0, 20, 1000)

s = pd.Series(np.sin(t))
plt.plot(t, s)
plt.show()