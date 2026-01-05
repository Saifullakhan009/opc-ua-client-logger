SAIF ULLA KHAN
TOPIC : Python-based OPC UA server.

Step 1: 
Open Project Folder
Open VS Code
Open the project folder:
ASSIGNMENT_OPC
Open the integrated terminal.

Step 2: 
Create Python Virtual Environment
Run the following command to create a virtual environment:
--> python -m venv venv

Step 3: 
Activate Virtual Environment
Activate the virtual environment using:
--> .\venv\Scripts\Activate.ps1
After activation, the terminal prompt will show:
(venv)

Step 4: 
1. Install Required Python Libraries
2. Install all required dependencies inside the virtual environment:
--> pip install opcua pandas pytz

Step 5: 
1. Start the OPC UA Server (Simulator)
Run the OPC UA server using:
--> python server.py

Step 6: 
1. Open a New Terminal for the Client
2. Open a new terminal tab in VS Code
Activate the virtual environment again:
--> .\venv\Scripts\Activate.ps1

Step 7: 
1. Run the OPC UA Client
2. Start the client using:
--> python client.py

Step 8: 
1. Verify Logged Data
2. Open the output folder
You will see CSV files created hourly in the format:
--> OPC_Log_YYYY-MM-DD_HH.csv
3. Each CSV file contains:
    Timestamp (24-hour format)
    Epoch time (UTC)
    Tag1 to Tag10 values

Step 9: 
Continuous Execution
--> The client runs continuously
--> Data is read once every minute
--> A new CSV file is created automatically when    the hour changes

To stop execution:
--> Press Ctrl + C in the client terminal
--> Then stop the server terminal

Step 10: 
Generate Sample Output
Allow the client to run for at least 2 hours to generate:
-->Minimum two hourly CSV files, as required in the assignment.

Result:
After completing the above steps:
OPC UA Server is running successfully
OPC UA Client reads 10 dummy tags every minute
Data is logged into hourly CSV files
All assignment requirements are fulfilled