import re

#Email verification function
def is_valid_email(email):
    """This function checks if the email is validate or not"""

    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9_.+-]+\.[a-zA-Z0-9_.+-]'

    return re.match(pattern, email) is not None

##Calling the function

print(is_valid_email("test@example.com")) 
print(is_valid_email("invalid-email"))

