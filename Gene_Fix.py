import turtle

# 1. DNA sequences and mission information
references = ['CCTGAGGAG', 'ATGCAAGCT', 'ATGCCAGCT']
mutations = ['CCTGTGGAG', 'ATGTAAGCT', 'ATGCAGCT']
titles = ['Missense: Sickle cell', 'Nonsense mutation', 'Frameshift mutation']
explanations = [
    'GAG codes for glutamic acid. GTG codes for valine.',
    'TAA is a stop codon. CAA codes for glutamine.',
    'Inserting the missing base restores the reading frame.'
]
colors = {'A': 'lightgreen', 'T': 'lightblue', 'G': 'yellow', 'C': 'pink'}

# 2. Write text at a given position
def write_text(pen, text, x, y):
    pen.goto(x, y)
    pen.write(text, font=('Arial', 14, 'normal'))

# 3. Draw each nucleotide as a colored circle
def draw_dna(pen, dna, y):
    x = -520
    for i in range(len(dna)):
        pen.goto(x, y)
        pen.dot(32, colors[dna[i]])
        write_text(pen, dna[i], x - 7, y - 12)
        write_text(pen, str(i + 1), x - 5, y + 20)
        x = x + 36

# 4. Replace or insert a nucleotide using string slicing
def repair_dna(dna, position, base, mission):
    index = position - 1
    if mission == 2:
        return dna[:index] + base + dna[index:]
    else:
        return dna[:index] + base + dna[index + 1:]

# 5. Set up the Turtle window
screen = turtle.Screen()
screen.setup(1120, 520)
screen.title('GeneFix')
screen.bgcolor('white')
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.speed(0)
pen.color('navy')
screen.tracer(0)

# 6. Play the three missions
for mission in range(3):
    reference = references[mission]
    dna = mutations[mission]
    pen.clear()
    write_text(pen, 'GENEFIX - DNA Repair Lab', -530, 205)
    write_text(pen, 'Mission ' + str(mission + 1) + ': ' + titles[mission], -530, 155)
    write_text(pen, 'Reference DNA', -530, 100)
    draw_dna(pen, reference, 50)
    write_text(pen, 'Mutated DNA', -530, -5)
    draw_dna(pen, dna, -55)
    screen.update()

    # Repeat until the player repairs the DNA
    while dna != reference:
        question = 'Enter the position to replace:'
        limit = len(dna)
        if mission == 2:
            question = 'Insert a base BEFORE which position?'
            limit = len(dna) + 1
        position = screen.numinput('DNA repair', question, minval=1, maxval=limit)
        if position is None:
            turtle.bye()
            raise SystemExit
        base = screen.textinput('DNA repair', 'Enter A, T, G or C:')
        if base is None:
            turtle.bye()
            raise SystemExit
        base = base.strip().upper()
        if base in colors and position == int(position):
            repaired = repair_dna(dna, int(position), base, mission)
            if repaired == reference:
                dna = repaired
                break
        screen.textinput('Try again', 'Incorrect repair. Press OK to try again.')

    pen.clear()
    write_text(pen, 'Mission complete!', -530, 150)
    write_text(pen, 'Repaired DNA', -530, 100)
    draw_dna(pen, dna, 50)
    write_text(pen, explanations[mission], -530, -40)
    screen.update()
    screen.textinput('Success', 'Repair successful! Press OK to continue.')

pen.clear()
write_text(pen, 'All three missions complete!', -200, 40)
write_text(pen, 'Click the window to exit.', -200, -10)
screen.update()
screen.exitonclick()
