# Email Validation Project in Python

print("===== Email Validation Project =====")

email = input("Enter your Email: ")

# 1. Check minimum length
if len(email) >= 6:

    # 2. First character must be an alphabet
    if email[0].isalpha():

        # 3. Should contain only one @
        if ("@" in email) and (email.count("@") == 1):

            # 4. Check position of last dot (.) 
            if (email[-4] == ".") or (email[-3] == "."):

                # 5. No spaces allowed
                if " " not in email:

                    # 6. Valid characters check
                    for ch in email:
                        if ch.isalpha() or ch.isdigit() or ch in ['@', '.', '_']:
                            continue
                        else:
                            print("❌ Invalid Email: Contains wrong character")
                            break
                    else:
                        print("✅ Valid Email Address!")
                else:
                    print("❌ Invalid Email: Spaces not allowed")
            else:
                print("❌ Invalid Email: Wrong dot position")
        else:
            print("❌ Invalid Email: Must contain exactly one '@'")
    else:
        print("❌ Invalid Email: First character must be an alphabet")
else:
    print("❌ Invalid Email: Length must be at least 6 characters")
