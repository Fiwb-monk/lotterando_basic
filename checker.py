for i in range(1,5):

    filename = f"lottery{i}.txt"

    with open(filename, "r") as file:

        data = file.read()

        if "you won" in data:

            print(f"Winner found! after {i} checks")
            break