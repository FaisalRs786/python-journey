import time
taketimesdatatype = time.strftime('%H:%M:%S')
print(taketimesdatatype)
takehouronly = time.strftime('%H')
print("hour is",takehouronly)
takeminutesonly = time.strftime('%M')
print("minutes are",takeminutesonly)
takesecondsonly = time.strftime('%S')
print("seconds are",takesecondsonly)

if(float(takehouronly)>4 and float(takehouronly)<12):
    print("good morning")
elif(float(takehouronly)>=12 and float(takehouronly)<=16):
    print("good afternoon")
elif(float(takehouronly)>=17 and float(takehouronly)<=20):
    print("good evening")
else:
    print("good night")