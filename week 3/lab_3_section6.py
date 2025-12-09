# lab_3_section6.py

import getpass
from pathlib import Path

import bcrypt
import pyotp
import qrcode

if __name__ == "__main__":
    print("SECTION 6: Complete Auth")

    # ---------- REGISTRATION PHASE ----------
    # Choose username and password
    username = input("Choose username [student01]: ").strip() or "student01"
    password = getpass.getpass("Choose password   [MyP@ssw0rd123]: ").strip() or "MyP@ssw0rd123"

    # Hash the password with bcrypt
    pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    # Generate TOTP secret
    totp_secret = pyotp.random_base32()

    # Build provisioning URI (for QR code)
    issuer = "GoldAuth"
    totp = pyotp.TOTP(totp_secret)
    uri = totp.provisioning_uri(name=username, issuer_name=issuer)


    out_path = Path(__file__).with_name(f"{username}_totp_qr.png")
    qrcode.make(uri).save(out_path)

    print("\n[REGISTERED]")
    print(f"User: {username}")
    print("Password: (hidden, stored as bcrypt hash)")
    print(f"TOTP secret (store server–side): {totp_secret}")
    print(f"QR saved to: {out_path}")
    print("Scan it with Google Authenticator/Authy.\n")

    # ---------- LOGIN PHASE ----------
    print("Now open the PNG file next to this script and scan it in your Authenticator app.")
    input("Press Enter when ready to test login...\n")

    # Ask for password again
    login_password = getpass.getpass("Password: ").strip()

    # Check password with bcrypt
    if not bcrypt.checkpw(login_password.encode("utf-8"), pw_hash):
        print("Wrong password.")
        print("Login successful? False")
    else:
        # DEBUG: show the current TOTP the server expects
        debug_totp = pyotp.TOTP(totp_secret).now()
        print("Server's current TOTP (debug):", debug_totp)

        # Ask for the 6-digit TOTP code from Google Authenticator
        code = input("6-digit TOTP code: ").replace(" ", "").strip()

        totp = pyotp.TOTP(totp_secret)
        if totp.verify(code):
            print("Correct 2FA code.")
            print("Login successful? True")
        else:
            print("Wrong 2FA code.")
            print("Login successful? False")
