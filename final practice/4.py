with open("poem.txt") as f:
    t = f.read().lower()
    if "twinkle" in t:
      print("yes it contains twinkle")
    else:
      print("no it does not contain twinkle")

