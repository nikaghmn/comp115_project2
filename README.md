
# Gene fix
## Description

For our second project in comp 115 we decided to do a game about genetics called Gene Fix. 
It is a game with three different missions for you to complete.

The three missions are about three different mutations Missense, Nonsense and Frameshift. 

- **Missense mutations** are when a single amino acid base is switched for a different one.

- **Frameshift mutations** shift three grouped amino acids and alter them.

- **Nonsense mutations change** an amino acid which results the group to be changed into a stop codon. 

## How to play
Run the code and you will see a screen with two DNA sequences, one is a reference the other is the mutated one that you need to fix.

You will also see a bar in the middle which you will need to type into.

Take a look at the mutated DNA and see if it corresponds to the reference DNA.

When you identify the mutation, enter the postion number (base) in which it is located. 

Once you enter the correct position number you will need to choose a new base to replace the old one with.

Once you have entered the correct base you will be taken to the next mission.

Complete the rest of the missions and you are done!


## How the code works:
**Lists (references, mutations, titles, explanations):** Store the information for the three missions. Each index represents a different mission 

**Dictionary(colors):** connect each nucleotide (A,C,T,G) to its corresponding color.

**write_text(pen, text, x, y):** this function displays the texts at a specific position in the Turtle window using x and y coordinates. 

**draw_DNA:** Loops through the DNA sequence, and draws a colored circle for each nucleotide. The x-coordinate increases by 36 after each iteration to place the circles next to each other. 

**repair_dna (dna, position, base, mission):** Converts the player's position into a Python index by subtracting 1. Then it uses string slicing to repair the DNA: 

- dna[:index] + base + dna[index + 1:] replaces an existing nucleotide.
- dna[:index] + base + dna[index:] inserts a missing nucleotide without removing another one.

**for mission in range(3):** Runs the three missions by accessing the corresponding information from the lists.

**while dna != reference:** Repeats the repair process until the mutated DNA matches the reference DNA. 

**screen.numinput() and screen.textinput():** Allow the player to enter the nucleotide position and the correct base. The strip() and upper() methods remove extra spaces and convert lowercase letters to uppercase.

**if repaired == reference:** Compares the repaired DNA with the original reference sequence. If they match, the mission is completed; otherwise, the player tries again. 

**pen.clear() and screen.update():** Remove previous drawings and refresh the window to display new information.





## How to Run the Program

1. Make sure Python is installed on your computer.
2. Open the `Gene_Fix_Game.py` file in VS Code or another Python IDE.
3. Run the program.
4. You will see the game start screen.

## Authors
Ana Sofía Ochoa and Nika Ghanbari

COMP 115 — Capilano University

Fall 2026



