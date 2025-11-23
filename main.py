from pyscript import document

def GWA(event):
    #These gets the value typed of the first and last name from the input boxes 
    first = document.getElementById("first").value
    last = document.getElementById("last").value

    #This is to combine both the variable of the first and last name
    name = f"{first} {last}"

    #Tuple that contains all the subjects
    subjects = ("Science", "Math", "English", "Filipino", "ICT", "PE")

    #Get the grades values from the input boxes
    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)

    #Calculate the GWA
    result = (science + math + english + filipino + ict + pe) / 6

    #Compile the given names and grades
    text = (
        f"Name: {name}\n\n" #used \n as a line break
        f"Science: {science}\n"
        f"Math: {math}\n"
        f"English: {english}\n"
        f"Filipino: {filipino}\n"
        f"ICT: {ict}\n"
        f"PE: {pe}\n"
    )

    #Display the name and grades of the student
    document.getElementById("grades").innerText = text

    #Display the student's GWA in the results id line in the HTML file
    document.getElementById("results").innerText = f"Your General Weighted Average is {result:.2f}"

    #To check if all the grades of the student is between 0 to 100
    if not all(0 <= g <= 100 for g in [science, math, english, filipino, ict, pe]):
        document.getElementById("grades").innerText = "It have surpass 100"
        document.getElementById("results").innerText = ""
        return