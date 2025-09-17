from pyscript import display, document

def genmessage(e):
        name = document.getElementById("name").value
        age = document.getElementById("age").value
        school = document.getElementById("school").value
        # Clear previous output before displaying new content
        document.getElementById("output1").innerHTML = ""
        document.getElementById("output2").innerHTML = ""
        display(f"Name: {name}", target="output1")
        display(f"Age: {age}", target="output1")
        display(f"School: {school}", target="output1")
        display(f'''{name} is {age} years old and studies at {school}.
        This information was gathered using "<input>" elements and
        displayed using a multi-line string in Python via 'PyScript'. ''', target="output2")

