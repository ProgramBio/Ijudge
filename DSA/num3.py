"""i_hate"""
def cstt(text_in):
  """I hate"""
  var = text_in.strip('()').split(', ')
  for i in range(2):
    if "." in var[i]:
      var[i] = float(var[i])
    else:
      var[i] = round(float(var[i]), 1)
  var.reverse()
  var = tuple(var)
  return var
print(cstt(input()))
