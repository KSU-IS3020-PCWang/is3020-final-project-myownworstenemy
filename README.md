# IS 3020 Final Project

## Student and Project Information

- Student name: Bryson Bueno
- GitHub username: myownworstenemy
- Project title: Clothing Resale Tracker
- Application purpose: The purpose of this resale tracker is to keep better record of inventory and revenue over time from selling clothes you no longer wear or need.

## How to Run the Application

The resale tracker application was ran and tested on Python 3.9.6 so that version at the least will be needed. No other items will need to be installed to use this. 

The following files are required for the application to run:
resale_tracker.py
data/inventory.csv (created upon first time app saves)

How to run:
1. Open terminal in code editor or on device, ensuring the directory is the same as project location and that the app is at the top. 
2. Enter "python(3) resale_tracker.py" and press enter. Only write whats inside the quotes, and the 3 may not be needed as it differs between devices and versions.
3. The menu will then appear, enter your choice based on the presented prompt and choices given.
4. When finished, choose option 8 at the main menu to save the inventory and close out the program. 

As mentioned, the app must be at the top of the project folder so it can correctly read and write the data folder with inventory.csv inside.

## Major Features

1. The ability to add items where you are then prompted to enter information for brand, item type, size, condition, platform, acquistion price, and listing price.
2. Viewing your inventory to know how many items you are tracking and what is being tracked with its details and status.
3. Search and filter features allows sellers with a higher amount of items listed to be able to find specific items under a certain criteria. The option will allow for searches for keywords, or filtering by status of the item or platform.
4. Marking an item as sold by entering the ID under that menu option will change the items status after entering the information of the sell date and price. 
5. Updating the items status is a feature on this application which will allow you to change the status of an item based on listed, offer pending, sold, shipped. and completed.
6. Removing an item is possible for whatever reason you need to do so. There is a second step confirmation to ensure there are no accidentally deletions.
7. Earnings summaries are a core feature that is essential for the purpose of the application. It totals your whole inventory by items tracked overall, amount sold, amount listed, total spent, total earned, total profit, and the average price of sales.
## Python Concepts Used

Functions
The application is split into 4 useful functions that ensure the application runs smoothly. 
    load_inventory() - returns the list of items
    next_id() - returns the next ID number
    find_item() - returns an item
    None - if ID doesn't exist

Collections
Due to the inventory being a list of dictionaries, items are added and removed with append() and remove().

Conditionals
The progrom uses if/elif/else to progress the menu to the next function. The else is to replay the menu options if what selected is not an option.

Loops
While loop is used to keep the application running until the option to save and exit is selected. For loops are used to print items, find an ID, match searches, and adding totals.

File Persistence
load_inventory() opens the CSV. readline() is used to skip the header at start. split(",") is used to split lines throughout while save_inventory() will rewrite the whole file on the header and the lines for the items.

Exception Handling
load_inventory() looks for FileNotFoundError to stop application from crashing and instead start empty. ValueError is in place in case a line could not be read. ValueError is also used when the wrong values is inputed, ie. text instead of number. 


## Data Files

data/inventory.csv stores one row per item.
    id - automatically assigned number to item
    brand - items brand
    item - type of item / name of item
    size - size of item
    condition - condition of the item
    platform - app/site item is listed
    cost - how much you got the item for
    list_price - asking price of the item
    sale_price - price you sold the item for
    status - status of item such as listed, offer pending, sold, shipped, or completed
    date_sold - date the item sold, None if it is not. 

## Testing Summary

First run had no data file existing to test the auto generation of it as well as testing the application not crashing when not found. Added items and ensure it stayed in inventory, while saving, exiting, relaunching, and testing if items retained in the inventory. Tested typing text on the number prompts to ensure the application did not crash. Entered an invalid menu number to test the looping. Entered an ID to ensure the menu kicks back to the menu. Tested inventory and summary while the fields are empty to ensure no error is prompted. Removed an item, saved and exited, and relaunched to check if progress saves. 

## AI Use

-Added a new function named ask_for_text() that will prevent from lines breaking when a comma is used in item description.
-Fixed a bug with update_status() where an item can be marked as sold with no sales price, which can affect the earnings summary.
-Added a quality of life addition to the delete item option, allowing a whole "yes/no" instead of "y/n".

