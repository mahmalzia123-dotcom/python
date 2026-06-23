f=open("poem.txt")
content=f.read()
if("twinkle" in content):
  print("twinkle is present")
else:
  print("The word twinkle is not prrsent in the content")
f.close()