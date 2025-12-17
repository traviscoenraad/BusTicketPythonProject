# BusTicketPythonProject
A user interface for the NCTX bus ticketing system using data from a CSV file

<strong>Main.py</strong>

<ul>
  <li><strong>Use Case 1</strong>
  <p>Display a welcome message</p>
  <p>Display a list of options</p>
  <p> I will store my options as a list of strings</p>
  <p>Display the option chosen</p></li>
</ul>

<strong>CategoryClass.py</strong>

<img width="487" alt="Category Class Diagram" src="https://olympus.ntu.ac.uk/user-attachments/assets/ad59ccde-86f0-46b7-a956-9e9b280c4819" />

<ul>
  <li><strong>Use Case 2</strong>
  <p>Created a Category Class with constructor and getters. Made a Class Diagram.</p>
  <p>Wrote code to read the csv file.</p>
  <p>Pick Categories and add them to 2 different lists.</p>
  <p>Display the information. CategoryList will display the title of the tickets. CategoryObjectList will display the title and description of the tickets.</p></li>
</ul>

<strong>TopUpClass.py</strong>

<p>class diagram</p>

<ul>
  <li><strong>Use Case 4</strong>
  <p>The plan is to create a TopUpClass.py</p>
  <p>Then make varibales getter setters and a constructor</p>
  <p>Create a function in file handler to read from the csv and load the data we need for top ups</p>
  <p>then finally store the updated prices in a list so that we never edit the original csv</p>
  <p>I also store the price in pounds not pence</p></li>
</ul>

<strong>FileHandler.py</strong>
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

<strong>Admin</strong>

<strong>Customer</strong>

