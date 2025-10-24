from tkinter import messagebox
from tkinter import *
from tkinter import simpledialog
import tkinter
from tkinter import filedialog
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from keras.models import Sequential
from keras.layers.core import Dense,Activation,Dropout
from keras.callbacks import EarlyStopping
from sklearn.preprocessing import OneHotEncoder
from keras.optimizers import Adam
from keras.utils.np_utils import to_categorical

main = tkinter.Tk()
main.title("Ground Water Modeling")
main.geometry("1300x1200")
global data
global X
global y
global X_train, X_text, y_train, y_test
def upload():
  global data
  data=pd.read_csv("Dataset\WaterLevel.csv")
  text.delete('1.0', END)
  text.insert(END,data.head(10));

def preprocess():
  global X_train, X_test, y_train, y_test,data,X,y
  data['Situation']=data['Situation'].map({'EXCESS':1,'SEMICRITICAL':2,'MODERATED':3,'CRITICAL':4})
  #X=data[['Recharge from rainfallMonsoon season','Recharge from other sources','Recharge from rainfallNon-monsoon season','Total_Rainfall','Natural discharge during non-monsoon season','Net annual groundwater availability','Irrigation','Domestic and industrial uses','Total_Usage','Projected demand for domestic and industrial uses upto 2025','Groundwater availability for future irrigation use']]
  #y=data['Situation']
  X=data.values[:, 1:11]
  y=data.values[:, 12]
  indices = np.arange(X.shape[0])
  np.random.shuffle(indices)
  X = X[indices]
  y = y[indices]
  y = to_categorical(y)
  X_train, X_test, y_train, y_test =train_test_split(X, y, test_size=0.2, random_state=2)
  text.delete('1.0', END)
  text.insert(END,"Total Dataset Records: "+str(len(data))+"\n");
  text.insert(END,"80% Data Splitted As Training: "+str(len(X_train))+"\n")
  text.insert(END,"20% Data Splitted As Tresting: "+str(len(X_test))+"\n")
  
global r_acc,rfc_model
def runRForest():
  global r_acc,rfc_model
  rfc_model= RandomForestClassifier(n_estimators = 10)
  rfc_model.fit(X_train, y_train)
  pred_mdl=rfc_model.predict(X_test)
  racc=rfc_model.score(X_train, y_train)
  r_acc=racc*100
  text.delete('1.0', END)
  text.insert(END,"RandomForest Accuracy : "+str(racc*100)+"\n")
global model,acc 
def runDCNN():
    global model,acc
    model = Sequential()
    model.add(Dense(100, input_shape=(10,), activation='relu', name='fc1'))
    model.add(Dense(100, activation='relu', name='fc2'))
    model.add(Dense(5, activation='softmax', name='output'))
    optimizer = Adam(lr=0.001)
    model.compile(optimizer, loss='categorical_crossentropy', metrics=['accuracy'])
    print('ANN Neural Network Model Summary: ')
    print(model.summary())
    hist = model.fit(X_train, y_train, verbose=2, batch_size=5, epochs=100)
    results = model.evaluate(X_test, y_test)
    ann_acc = results[1] * 100
    print(ann_acc)
    accuracy = hist.history
    acc = accuracy['accuracy']
    acc = acc[99] * 100
    text.delete('1.0', END)
    text.insert(END,"DNN Accuracy : "+str(acc)+"\n")

def runPredict():
  filename = filedialog.askopenfilename(initialdir="Dataset")
  test = pd.read_csv(filename)
  test = test.values[:, 0:10]
  predict = model.predict_classes(test)
  text.delete('1.0', END)
  for i in range(len(test)):
    if str(predict[i]) == '1':
      msg = "Ground Water Level is: 5 Cubic Meters"
      text.insert(END,""+str(test[i])+":"+str(msg)+"\n")
    if str(predict[i]) == '2':
      msg = "Ground Water Level is: 6 Cubic Meter"
      text.insert(END,""+str(test[i])+":"+str(msg)+"\n")
    if str(predict[i]) == '3':
      msg = "Ground Water Level is: 5.5 Cubic Meters"
      text.insert(END,""+str(test[i])+":"+str(msg)+"\n")
    if str(predict[i]) == '4':
      msg = "Ground Water Level is: 7 Cubic Meters"
      text.insert(END,""+str(test[i])+":"+str(msg)+"\n")
global r_acc,acc       
def runGraph():
  global r_acc,acc
  bars = ['RandomForest Accuracy','DCNN']
  height = [r_acc,acc]
  y_pos = np.arange(len(bars))
  plt.bar(y_pos, height)
  plt.xticks(y_pos, bars)
  plt.show()
  
  
    
  
  
  

font = ('times', 16, 'bold')
title = Label(main, text='Groundwater Level Prediction Using Random Forest And DCNN')
title.config(bg='#000F63', fg='white')  
title.config(font=font)           
title.config(height=3, width=120)       
title.place(x=0,y=5)

font1 = ('times', 13, 'bold')
uploadButton = Button(main, text="Upload Ground Water Dataset", command=upload)
uploadButton.place(x=50,y=100)
uploadButton.config(font=font1)  

pathlabel = Label(main)
pathlabel.config(bg='brown', fg='white')  
pathlabel.config(font=font1)           
pathlabel.place(x=460,y=100)

exploreButton = Button(main, text="Generate Train &Test Model",command=preprocess)
exploreButton.place(x=50,y=200)
exploreButton.config(font=font1)

processButton = Button(main, text="Run Random Forest Algorithm",command=runRForest)
processButton.place(x=350,y=200)
processButton.config(font=font1)

SVMButton = Button(main, text="Run DCNN Algorithm", command=runDCNN)
SVMButton.place(x=50,y=250)
SVMButton.config(font=font1)

rlButton = Button(main, text="Upload Test Data & Predict Ground Water", command=runPredict)
rlButton.place(x=250,y=250)
rlButton.config(font=font1)
 

ComparisionButton = Button(main, text="Accuracy Graph Between Random Forest And DCNN", command=runGraph)
ComparisionButton.place(x=650,y=250)
ComparisionButton.config(font=font1)




font1 = ('times', 12, 'bold')
text=Text(main,height=20,width=150)
scroll=Scrollbar(text)
text.configure(yscrollcommand=scroll.set)
text.place(x=10,y=350)
text.config(font=font1)


main.config(bg='#049D3E')
main.mainloop()
