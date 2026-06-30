#load/save data   json.load()=read   json.dump()=write
import json
FILE_NAME = "restaurant.json"
def load_data():
   try:
      with open(FILE_NAME,'r') as file:
        return json.load(file)
   except FileNotFoundError:
        return{
            "order":[],
            "staff":[],
            "table":[]

        }

def save_data(data):
   with open(FILE_NAME,'w') as file:
     json.dump(data, file,indent=4) #indent is to make it more human readable

if __name__ == '__main__':
    #test after laoding(read)
  data = load_data()
  print("loaded_data:", data)

    #test saved data(write)
  save_data(data)
  print("saving successful")




