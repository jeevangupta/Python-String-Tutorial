#!/usr/local/bin/python3
#command to run the file: python3 ./string_update.py

String = "string update example"
print("original string : ",String)

String = String[:-7] +  "using indexing"

print("\nstring after update : ",String)
