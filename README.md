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
  <li><strong>Use Case 1: Start Program</strong>
  <p>The system displays a welcome message and a menu containing options to buy a ticket view purchase history or exit the program.</p></li>
</ul>

<ul>
  <li><strong>Use Case 2: Load Ticket Data</strong>
  <p>The system reads the ticket categories and top-up data from a CSV file using dictionary-based reader. If the file is missing an error message will be displayed.</p></li>
</ul>

<ul>
  <li><strong>Use Case 3: View Ticket Categories</strong>
  <p>The user selects an option to buy a ticket. The system will then display a list of available ticket categories and ask the user to choose one.</p></li>
</ul>

<ul>
  <li><strong>Use Case 4: View Top-Up Options</strong>
  <p>After selecting a category, the system will then display all available top-up options for that category. This includes price and entitlement details.</p></li>
</ul>

<ul>
  <li><strong>Use Case 5: Purchase Ticket</strong>
  <p>The user selects a top-up option to purchase and then the system records the purchase and writes it to a CSV file.</p></li>
</ul>

<ul>
  <li><strong>Use Case 6: View Purchase History</strong>
    <p>The user selects the option to view their previous purchases. The system displays all past purchases and the total amount spent.</p></li>
</ul>

<ul>
  <li><strong>Use Case 7: Exit Program</strong>
  <p>The user selects the exit option and the system terminates.</p></li>
</ul>

# Class Diaagrams
<strong>CategoryClass.py</strong>

<img width="487" alt="Category Class Diagram" src="https://olympus.ntu.ac.uk/user-attachments/assets/ad59ccde-86f0-46b7-a956-9e9b280c4819" />

<strong>TopUpClass.py</strong>

<img width="380" alt="TopUp Class Diagram" src="https://olympus.ntu.ac.uk/user-attachments/assets/327b784f-b305-456e-b6b6-9247fc5adc0f" />

# Testing

<p>Testing was done throughout the developemnt of the system to check functionality and invalid inputs.</p>

<ul>
  <li><strong>File Handling Testing</strong>
  <p>Tested the program to confirm that 'FileNotFoundError' is handled with no crashing for 'mobile_products.csv'.</p></li>
</ul>

<ul>
  <li><strong>Menu Testing</strong>
  <p>Entered non-numerical inputs when selecting menu options to confirm 'ValueError' handling.</p></li>
</ul>

<ul>
  <li><strong>Purchase Testing</strong>
  <p>Purchased multiple tickets in a single session and confirmed that all purchases were written to 'buyList.csv'.</p>
  <p>Restarted the program to see if prevoius purchases reloaded correctly and were displayed.</p></li>
</ul>
