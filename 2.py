<<<<<<< HEAD
print("x y w z")
for x in [0, 1]:   
    for y in [0, 1]:
        for w in [0, 1]:
            for z in [0, 1]:
                if ( not ( x or not(z) ) and ( y <= w)) == 1:
                    print(x,y,w,z)
=======
print('x y z w F')
for x in range(2):
 for y in range(2):
  for z in range(2):
   for w in range(2):
    if ((x <= y) and (y <= z) and (z <= w)):
        print(x, y, z, w, 1)
>>>>>>> 0d4154b503bf437fcb2dbe8409ed0a2675361a0f
