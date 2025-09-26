import argparse

# Following section will parse files that supply hex input

def read_hex(path):
	with open(path, "r") as f:
		return bytes.fromhex(f.read().strip())

parser = argparse.ArgumentParser()
parser.add_argument("--pt", required=True, help="File Containing plaintext hex")
parser.add_argument("--ct", required=True, help="File Containing ciphertext hex")
parser.add_argument("--et", required=True, help="File Containing encrypted hex")
args = parser.parse_args()

pt = read_hex(args.pt)
ct = read_hex(args.ct)
et = read_hex(args.et)

# Following section will do the simple math to XOR the input

def xor(x, y):
	return bytes(a ^ b for a, b in zip(x, y))

# This will generate the keystream derived from knowing the exact plain text and
# exact ciphered output after being put through a bad peice of encryption script
# This relies on the nonce and key being reused which is considered bad practice 

ks = xor(pt, ct)

#print("Keystream (hex):", ks.hex())

# This takes the keystream we generate and XORs it with our encrypted text to see
# if it outputs the correct thing. If not they probably didn't reuse the key or nonce

decrypted_text = xor(ks, et)

try:
	print("Decrypted Text: ", decrypted_text)
except Exception as e:
	print("Error decoding: ", str(e))
	print("Decrypted Text: ", decrypted_text)
