username = "jdupont"
# i want dot between j and dupont, with a function for every username


def format_username(username):
    # Drop any existing dot so already formatted usernames are not doubled
    username = username.replace(".", "")

    # Split the username into first letter and last name
    first_letter = username[0]
    last_name = username[1:]

    # Format the username with a dot
    formatted_username = f"{first_letter}.{last_name}"

    return formatted_username

# Test the function
formatted_username = format_username(username)
print(f"Formatted username: {formatted_username}")  # Output: j.dupont
# other usernames
usernames = ["asmith", "b.jones", "cwhite", "dblack", "e.green"]

print("Formatted usernames:")
for user in usernames:
    print(format_username(user))


