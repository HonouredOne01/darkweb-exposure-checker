import pandas as pd
import hashlib
import requests


# --------------------------
#  LOCAL CSV BREACH CHECK
# --------------------------
def check_local_breaches(email):
    try:
        breaches = pd.read_csv("breaches.csv")
        result = breaches[breaches['email'] == email]

        if not result.empty:
            return {"local_breach": True, "details": result.to_dict()}
        else:
            return {"local_breach": False, "details": None}

    except Exception as e:
        return {"local_breach": False, "details": f"Error: {e}"}


# --------------------------
#  LOCAL DARK WEB DUMP (TXT)
# --------------------------
def check_darkweb_dump(email):
    try:
        with open("darkweb_dump.txt", "r") as f:
            leaks = f.readlines()

        found = [line.strip() for line in leaks if line.startswith(email)]

        if found:
            return {"dump_breach": True, "details": found}
        else:
            return {"dump_breach": False, "details": None}

    except Exception as e:
        return {"dump_breach": False, "details": f"Error: {e}"}


# --------------------------
#  PASSWORD LEAK CHECK (HIBP API)
# --------------------------
def check_password_leak(password):
    if not password:
        return {"checked": False, "leaked": False}

    try:
        sha1 = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
        prefix = sha1[:5]
        suffix = sha1[5:]

        url = f"https://api.pwnedpasswords.com/range/{prefix}"
        res = requests.get(url)

        if res.status_code != 200:
            return {"checked": True, "error": "API returned error"}

        hashes = res.text.splitlines()

        for line in hashes:
            h, count = line.split(":")
            if h == suffix:
                return {"checked": True, "leaked": True, "count": count}

        return {"checked": True, "leaked": False}

    except Exception as e:
        return {"checked": True, "leaked": False, "error": str(e)}


# --------------------------
#  MAIN COMBINED CHECKER
# --------------------------
def darkweb_exposure_checker(email, password=None):

    results = {
        "email": email,
        "local_breaches": check_local_breaches(email),
        "dump_breaches": check_darkweb_dump(email),
        "password_leak": check_password_leak(password)
    }

    return results


# TESTING
if __name__ == "__main__":
    print(darkweb_exposure_checker("hari@example.com", "password123"))
