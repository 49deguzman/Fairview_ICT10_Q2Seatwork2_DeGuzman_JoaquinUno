from pyscript import document, display

def compute(e):  #obtain the values from the input fields

    name = (document.getElementById("inp1").value)
    gradeandsection = (document.getElementById("inp2").value)
    
    science = float(document.getElementById("sci").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("eng").value)
    filipino = float(document.getElementById("fili").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)

    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE']

    summary = f"""{subjects[0]}: {science:.0f}
        {subjects[1]}: {math:.0f}
        {subjects[2]}: {english:.0f}
        {subjects[3]}: {filipino:.0f}
        {subjects[4]}: {ict:.0f}
        {subjects[5]}: {pe:.0f}
            """



    display(f'Name: {name}\r{gradeandsection}', target="studentinfo")
    display(summary, target='studentgrades')
    display(f'Your general weighted average is {gwa:.2f}', target='finalgwa')
