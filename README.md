# BusTicketPythonProject

# Overview
<p>This project is a Bus ticket purchasing system developed in Python. It provides a menu-based interface that allows the user to view ticket categories, explore available top-up options, purchase tickets and review previous purchases.</p>
<p>This system reads ticket data from a CSV file and stores purchase history in a separate CSV file.</p>

# Program structure
<ul>
  <li>main.py</li>
  <p>Controls the program flow and user interaction.</p>
  <li>CategoryClass.py</li>
  <p>Defines the Category class used to represent ticket categories.</p>
  <li>TopUpClass.py</li>
  <p>Defines the TopUp class used to represent ticket top-up options.</p>
  <li>FileHandler.py</li>
  <p>Handles all file input and output. This includes reading from the main CSV file and writing/reading the purchase history to its own CSV file.</p>
  <li>MenuFunctions.py</li>
  <p>Contains functions related to displaying the menu and handling the user selection.</p>
</ul>

# Use Cases
<ul>
  <li><strong>Use Case 1</strong>
  <p>Display a welcome message</p>
  <p>Display a list of options</p>
  <p> I will store my options as a list of strings</p>
  <p>Display the option chosen</p></li>
</ul>

<ul>
  <li><strong>Use Case 2</strong>
  <p>Created a Category Class with constructor and getters. Made a Class Diagram.</p>
  <p>Wrote code to read the csv file.</p>
  <p>Pick Categories and add them to 2 different lists.</p>
  <p>Display the information. CategoryList will display the title of the tickets. CategoryObjectList will display the title and description of the tickets.</p></li>
</ul>

<ul>
  <li><strong>Use Case 3</strong>
  <p>Adding a try except for the file reader in Category Class to make sure that if the file is not found there will be an error message.</p>
  <p>Create a new file called FileHandler.py to handle all file reading and writing</p>
  <p>Move the csv file reader code from CategoryClass.py to FileHandler.py file.</p>
  <p>write code to write to a new csv file to display the details of previous tickets/history to show the customer the tickets they bought before.</p>
  <p>I will move the categoryList and categoryObjectList to my main.py</p>
  <p>Create a loadCategories function in FileHandler.py to handle the file reading</p>
  <p>I will then import FileHandler.py into the main.py so that I can use the loadCategories function.</p></li>
</ul>

<ul>
  <li><strong>Use Case 4</strong>
  <p>The plan is to create a TopUpClass.py</p>
  <p>Then make varibales getters and a constructor</p>
  <p>Create a function in file handler to read from the csv and load the data we need for top ups</p>
  <p>I also store the price in pounds not pence</p></li>
</ul>

<ul>
  <li><strong>Use Case 5</strong>
  <p>Creating a Category function in the main.py for the menu</p>
  <p>Creating a function for the top-up in main.py for the menu</p>
  <p>Making a purchase function for the user to purchase the top up</p>
</ul>

<ul>
  <li><strong>Use Case 6</strong>
  <p>Create a while loop to allow the user to purhcase multiple tickets instead of one and then having to run the program again</p>
  <p>Move all functions in main.py into its own file module called MenuFunctions.py</p>
  <p>Call the functions from MenuFunctions.py into main.py</p>
</ul>

<ul>
  <li><strong>Use Case 7</strong>
  <p>The user will be able to view a list of prevoiusly bought tickets</p>
  <p>The user will be able to safely exit the application when done using it</p>
  <p>The user will be able to view their total amount spent</p>
</ul>

# Class Diaagrams
<strong>CategoryClass.py</strong>

<img width="487" alt="Category Class Diagram" src="https://olympus.ntu.ac.uk/user-attachments/assets/ad59ccde-86f0-46b7-a956-9e9b280c4819" />

<strong>TopUpClass.py</strong>

<img width="380" alt="TopUp Class Diagram" src="https://olympus.ntu.ac.uk/user-attachments/assets/327b784f-b305-456e-b6b6-9247fc5adc0f" />
