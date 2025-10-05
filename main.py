from pyscript import document, display

brand_name="MAGNOLIA SEES" #used a string value here to refer to the brand name
brand_owner="Zion Fabul" #used a string value here to refer to the brand owner
year_established=2025 #used an integer value here since the year is a whole number
tax_rate= 1.20  #used a float value here to make the tax calculation easier
# I only declared the variables that I would need for the order summary to avoid redundancy

def send_order(e):
    """
    Processes the order, validates input, calculates total,
    and displays a single order summary without duplication.
    e: Event object (not used in this function)
    """
    # Clear previous output just in case if any chages were made in the order
    document.getElementById("output").innerHTML = ""

    total = 0
    if document.getElementById("it1").checked:
        total += int(document.getElementById("it1").value)*(tax_rate) #I added the tax rate here so that it would be included in the total price
    if document.getElementById("it2").checked:
        total += int(document.getElementById("it2").value)*(tax_rate)
    if document.getElementById("it3").checked:
        total += int(document.getElementById("it3").value)*(tax_rate)#code here is simillar to the one I previously did for drill 1, and 2, but this code speicfically can be seen on my skills test
    if document.getElementById("it4").checked:
        total += int(document.getElementById("it4").value)*(tax_rate)
    if document.getElementById("it5").checked:
        total += int(document.getElementById("it5").value)*(tax_rate)

    Name = document.getElementById("name").value.strip()
    Address = document.getElementById("add").value.strip()    #pls check docs for my reference here. But to clarify i used strip so the spaces between values would be removed and would not interfere with the rest of the validation
    PhoneNo = document.getElementById("phono").value.strip()

    # Input validation—so if the user misses any details or enters invalid phone number it would show an error message
    if not Name or not Address or not PhoneNo:
        display("Please fill in all customer details before placing an order.", target="output")
        return
    if not PhoneNo.isdigit() or len(PhoneNo) < 10:  #found this online pls check references, and for the len part i used the study notes as reference 
        display("Invalid phone number. Please enter at least 10 digits.", target="output") #did this part so the phone number would only accept numbers, and like would fit the standard phone no. length in the PH
        return
    if total == 0:
        display("Please select at least one item before placing an order.", target="output")
        return
    
    total = "{:.2f}".format(total)  #formats the total to 2 decimal places for a cleaner look, for reference: i used this same code for drill 1

    SUMMARY = f"""
 Thank you so much {Name} for your order! Here is your order summary:   
-------------------------
Name: {Name}
Address: {Address}
Phone Number: {PhoneNo}
-------------------------
Total Amount: ₱{total} (with a 20% tax inclusion)
-------------------------
Your order is now being processed. Thank you for shopping with MAGNOLIA SEES! (brand established in {year_established} by {brand_owner})
"""
    display(SUMMARY, target="output")
