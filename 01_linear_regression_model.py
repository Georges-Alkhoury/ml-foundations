import numpy as np
import matplotlib.pyplot as plt

#je vais introduire le vecteur x_train et y_train
x_train = np.array([1.0,2.0])
y_train = np.array([300.0,500.0])
print(f"x_train: {x_train}")
print(f"y_train: {y_train}")

#on intriduit m c'est le nombre des exemples qu'on a mit dans notre programme
print(f"x_train.shape: {x_train.shape}")
m = x_train.shape[0]
print(f"Number of training examples is {m}")

"""ou on utilise len
m=len(x_train)
print(f"Number of training examples is {m}")
"""

#Training example x_i, y_i
i=0
x_i = x_train[i]
y_i = y_train[i]
print(f"(x_({i}),y({i}))=({x_i},{y_i}))")

#Plot the data points
plt.scatter(x_train, y_train, marker='x', c='r')
#put a title
plt.title("Housing prices")
#put a label for y-axis
plt.ylabel("Price (in 1000s of dollars)")
#pt a label for x-axis
plt.xlabel("Size (1000 sqft)")
plt.show()

w = 200
b = 100

#defninir la fonction
def compute_model_output(x, w, b):
  m=x_train.shape[0]
  f_wb = np.zeros[m]
  for i in range(m):
    f_wb[i] = w*x[i] + b
  return f_wb

#application de la fonction
tmp_f_wb = compute_model_output(x_train, w, b)
plt.plot(x_train, tmp_f_wb, label='Prediction', c='b')
plt.scatter(x_train, y_train, marker='x', c='r', label='Actual Values')
plt.title("Housing prices")
plt.xlabel("Size (1000 sqft)")
plt.ylabel("Price (in 1000s of dollars)")
plt.legend()
plt.show()

#exemple de prediction
x_i=1.2
cost_1200sqft = w * x_i + b
print(f"${cost_1200sqft:.0f} thousand dollars") 


          
