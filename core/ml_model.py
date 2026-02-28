import numpy as np
import keras
from keras.models import Sequential
from keras.layers import Dense
from sklearn import preprocessing

def ohlc_to_candlestick(data):
    """
    Function to convert OHLC data to candlestick chart format.
    Mock implementation since full implementation is not in the thesis.
    """
    return np.array([data[0], data[1], data[2], data[3]])

def format_candle(data,lookback):
    first_row = 0
    arr = np.empty((1,lookback,4), int)
    for a in range(len(data)-lookback):
        temp_list = []
        for candle in data[first_row:first_row+lookback]:
            converted_data = ohlc_to_candlestick(candle)
            temp_list.append(converted_data)
        temp_list2 = np.asarray(temp_list)
        templist3 = [temp_list2]
        templist4 = np.asarray(templist3)
        arr = np.append(arr, templist4, axis=0)
        first_row=first_row+1
    return arr

def format_candle_X_Y(data,lookback,MinMax = False):
    if MinMax==True:
        scaler = preprocessing.MinMaxScaler()
    first_row = 0
    arr = np.empty((0,lookback,4))
    arr3 = np.empty((0,lookback,4))
    Y_list = []
    for a in range(len(data)-lookback):
        te_list = []
        te_list_raw = []
        for candle in data[first_row:first_row+lookback]:
            converted_data = ohlc_to_candlestick(candle)
            te_list.append(converted_data)
            te_list_raw.append(candle)
        te_list3 = [np.asarray(te_list)]
        te4 = np.asarray(te_list3)
        if MinMax==True:
            templist99 = scaler.fit_transform(te4[0])
            arr = np.append(arr, [templist99], axis=0)
        else:
            arr = np.append(arr, te4, axis=0)
        temp_list7 = [np.asarray(te_list_raw)]
        templist8 = np.asarray(temp_list7)
        arr3 = np.append(arr3, templist8, axis=0)
        converted_data_prediction = ohlc_to_candlestick(data[first_row+lookback])
        Prediction = converted_data_prediction[0]
        Y_list.append(Prediction)
        first_row=first_row+1
    arr2 = np.asarray(Y_list)
    return arr,arr2,arr3

def create_model(input_shape):
    model = Sequential([
        Dense(64, activation='relu', input_shape=(input_shape,)), # Input layer
        Dense(32, activation='relu'),                             # Intermediate layer
        Dense(1, activation='linear')                             # Output layer (linear for MSE usually)
    ])
    model.compile(optimizer='adam', loss='mse', metrics=['mae'])
    return model
