def nat():
  a = input('a=')
  b = input('b=')
  c = input('c=')


  def max(m, n, o):
    if m >= n :
        return m
    elif n >= o and n >= m:
        return n
    elif o>=m and o>=n:
        return o
    else:
        print('Hi')


  print(max(a, b, c))
  nat()
nat()
