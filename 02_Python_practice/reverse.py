def reverse(text):
  if len(text)==0:
    return ""
  return text[-1]+reverse(text[:-1])
print(reverse("Samyu"))
