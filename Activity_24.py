# dictionaries

directions = {"kanluran":"West", 
              "silangan":"East", 
              "hilaga":"North", 
              "timog":"South", 
              "hilagang kanluran":"Northwest",
              "hilagang silangan":"Northeast",
              "timog kanluran":"Southwest",
              "timog silangan":"Southeast",
              }

print(directions["hilagang kanluran"])

for x, y in directions.items():
    print("tagalog is", x, "--- English is", y)