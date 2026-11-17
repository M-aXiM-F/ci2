import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import sys
def grapher(filename):
    contents = pd.read_csv(filename, delimiter=",", decimal=".") #reads csv file with delimeter "," and decimal "."
    X_axisname = contents.columns[0] #reads the first column name and makes it the X axis
    Y_axisname= contents.columns[1] #reads the second column name and makes it the Y axis
    X_axiscontents,Y_axiscontents = contents[X_axisname], contents[Y_axisname] #loads X and Y contents into variables
    plt.plot(X_axiscontents,Y_axiscontents, "ro") #plots the graph with red circles as points
    plt.xlabel("X")
    plt.ylabel("Y = X*2")
    plt.title("plot") #gives the plot title
    plt.savefig("graph.png") #saves the plot as "graph.png"
    print("Plot has been saved to 'graph.png'") #prints out a message when all is done
if __name__ == "__main__": #allows activation through bash prompt
    if len(sys.argv) == 2:
        grapher(sys.argv[1])
    else:
        print("Incorrect amount of parameters, expected 2 \ne.g. 'graph.py graph.csv'")
