def check_password  (pw: str) -> tuple[bool, list [str]]:
    issues = []
    if len(pw) < 8:
        issues.append("Must be at least 8 characters")
    if not any(ch.isdigit() for ch in pw ):
        issues.append("Must include at least 1 number." )
    if not any(ch.isupper() for ch in pw):
        issues.append("Must unclude at least 1 uppercaseletter.")
    specials = "!@#$%^&*()-_=+[]{}|;:,.<>?/" 
    if not any(ch in specials for ch in pw):
      issues.append("Must include at least 1 special character.")
    return (len(issues) == 0, issues)
def main():
    print("Password Strength Checker")
    print("Rules: 8+ chars, 1 number, 1 uppercase, 1 special character")
    while True:
        pw = input("\nEnter a password ( or type 'q' to quit: ").strip()
        if pw.lower()== "q":
            print("Goodbye!")
            break
        ok,issues = check_password(pw)
        if ok:
            print("Password is strong!")
            break
        else:
            print("weak password. Fix these:")
            for issue in issues:
                print("- " + issue)

main() 