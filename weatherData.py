import os
#This function is used for reading data from .csv file and put it in a list
def readFile():
  fileExists=os.path.exists("./data/weatherData.csv")
  dataList=[]
  if fileExists:
    with open("./data/weatherData.csv","r") as file:
      for line in file:
        row=line.strip().split(",")  #It is removing space and spliting it by ,
        dataList.append(row)  #Adding it to a list
    file.close()
    return dataList
  else:
    print("File does not exist")
#This function is used for finding the average temprature from the data list passed from the first function
def averageTemp(data):
  totalTemp=0.0
  for row in data[1:]: #It is starting from index 1, index 0 is a description text content
    temp=row[9] # Max temp data is found on the 9th index
    floatTemp=float(temp)
    totalTemp+=floatTemp
  
  averageTemp=totalTemp/(len(data)-1)
  return averageTemp



dataList = readFile()
averageTemprature = averageTemp(dataList)

print(f"Average Temprature: {averageTemprature:.2f} degrees Celsius")