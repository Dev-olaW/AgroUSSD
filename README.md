            # THE PROBLEM
The farmer doesn't know the real-time marketplace and can't connect to buyera
Kemi struggles with high costs and poor quality produce
There's no direct channel between the farmer and buyer
Finally, they have phones, but there is no connectivity yet between  farmer and buyer.

            # PROTOYPE
## For users.py file
user.py file defines what a User is and how a Farmer works.
We use a base class User to define shared properties: name, phone, location.
Farmer inherits from User and adds more infomation like: farm size, crops, PIN.
to_dict() lets us convert the object into a format we can save (like a JSON file).
from_dict() helps us create a Farmer object again from saved data.


### For storage.py file
This file will handle reading from and writing to a JSON file (to save the farmer's data).
load_farmers() reads the saved farmers from a file. If no file exists yet, it returns an empty list.
save_farmers(farmers) takes a list of farmers and saves it to farmers.json as text (JSON format).
We're using json to save data and os.path.exists() to check if the file exists


### For main.py file
This is the main menu where the farmer can Register, Log in, View profile, etc
We have a simple menu where the user chooses to register or log in.
After login, they can view their profile.
We keep running the menu in a while True loop until the user chooses to exit.
We use .to_dict() to save the farmer information, and .from_dict() to load them back.