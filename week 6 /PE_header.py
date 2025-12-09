import pefile

# Path to the executable i am analysing
sample = r"/Users/zahirmiah/Desktop/ProcessMonitor/Procmon.exe"

pe = pefile.PE(sample)

print("Entry Point:", hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))
print("Image Base:", hex(pe.OPTIONAL_HEADER.ImageBase))

print("\nImported DLLs and functions:")
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    print(" ", entry.dll.decode())
    for imp in entry.imports[:5]:  # first few functions per DLL
        if imp.name:
            print("  -", imp.name.decode())
