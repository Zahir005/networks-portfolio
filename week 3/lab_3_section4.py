
# lab_3_section4.py
import pyotp
import qrcode

def generate_zahir_qr():
    # Generate a new random base32 secret for TOTP
    secret = pyotp.random_base32()
    print("Generated TOTP secret for Zahir101:")
    print(secret)
    print()

    # Create provisioning URI (this is what goes inside the QR code)
    issuer = "GoldAuth"          
    account_name = "Zahir101"    

    totp = pyotp.TOTP(secret)
    uri = totp.provisioning_uri(name=account_name, issuer_name=issuer)

    print("Provisioning URI (for reference):")
    print(uri)
    print()

    # Generate QR code image
    img = qrcode.make(uri)
    output_file = "Zahir101_totp_qr.png"
    img.save(output_file)

    print(f"QR code saved as: {output_file}")
    print("Scan this QR with Google Authenticator. It will appear as:", account_name)

    return secret

if __name__ == "__main__":
    generate_zahir_qr()
