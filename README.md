# Smart Name Matching System

##  Project Description
This project is a Name Matching System that finds the most similar names from a dataset when a user enters a name.

It uses fuzzy string matching and threshold filtering to ensure reliable matches.


## ⚙ Requirements
- Python 3.8+
- Windows / Linux Laptop



##  Installation

Install dependencies:

pip install -r requirements.txt


##  How to Run

Run:

python app.py



##  Sample Input

Geeta  
Ganash  
Sitah  
Rahool  
Xyzabc  



##  Expected Output

For valid names:
Best Match + Similarity Score + Confidence Level

For random names:
"No reliable match found"



##  Technology Used
- Python
- RapidFuzz (Fuzzy Matching Library)



##  How It Works
1. Names dataset is stored in list format.
2. User enters a name.
3. System calculates similarity score using RapidFuzz.
4. If score is above threshold → Show match.
5. If score is below threshold → Show no reliable match.



##  Project Files
app.py → Main program  
matcher.py → Matching logic  
names_dataset.py → Dataset  
requirements.txt → Dependencies  


##  Verification
Test with:
Geeta → Should match Geetha  
Ganash → Should match Ganesh  
Xyzabc → Should show No reliable match  
