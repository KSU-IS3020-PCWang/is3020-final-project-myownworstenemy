# AI Improvement Record

## Original Development

The original verison was developed by me in Visual Studio Code.AI assistance was used but it was minimal. I used Claude to help me with concepts regarding the functions for the code. The core functions that were previously outlined in Part 1 was hand written by me and tested by me manually upon completion of the application. Claude was not used to produce code and every line was written myself. 

## AI Tools Used

- Anthropic Claude

## Improvements Requested

- Review the code and find any glaring issues that are bugged within the application.
- Quality of life fixes that can make the application better for use.

## Changes Accepted

- Suggested a fix to reject comma's as an input with a comma was a failing line, causing the item to disappear. It is a guard to prevent data loss that previously had no warning. Adds a new function named ask_for_text(). I tested it by adding a comma when asked to enter text so see if it would affect the CSV/Application.
- Suggested a fix in update_status() where the items' status could be changed without having a sale price, causing the numbers in show_summary() to appear off and not accurately. I tested this by running the application and viewing show_summary() with a variety of items, some being sold, some not.


## Changes Rejected or Revised

-A suggested addition that I modified but added was accepting "yes" and "no" for the item deletion confirmation. Claude suggested just yes, but I modified it to do no as well. 
-A suggested addition that I did rejected was to add a pause before returning to the menu. I rejected because I think it is an extra step between processes that are unnecessary. Claudes reasoning was to prevent longer inventories from being pushed off screen but with the menu not being too long, I don't see it as an issue. 


## What I Learned

What I learned by reviewing and applying AI-assisted improvements is that even though your application may work and return no errors, there are some code that not necessarily breaks your application but doesn't allow it to function as it should. AI can find those lines that you might briefly look over by AI, call it out, and help you fix it. Something else that I learned is that it is a good brainstorming tool to help you come up with new ideas to help innovate your application to feel better to use for the user. 
