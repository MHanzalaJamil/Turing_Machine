# Turing Machine Simulator (Even Number of 1's)

## Overview  
This project implements a **Turing Machine Simulator** using **Python (Tkinter GUI)**.  
It visually simulates the working of a Turing Machine that checks whether a binary string contains an **even number of 1’s**.

---

## Features  
- Interactive **Tkinter-based GUI**  
- Step-by-step tape and head visualization  
- Highlights current head position dynamically  
- Displays **accept/reject** messages based on result  
- Supports light/dark theme configuration  

---

## Logic Description  
- **State “even”**: machine starts here; switches to “odd” on reading a `1`.  
- **State “odd”**: switches back to “even” on reading a `1`.  
- **Accepts** input if it reaches the blank symbol `_` in the **“even”** state.  
- **Rejects** input if it reaches the blank symbol `_` in the **“odd”** state.  

---

## How to Run  
### Requirements
- Python 3.x  
- Tkinter (included with standard Python installations)

### Run Command
```bash
python TOA_Final.py
