v7=open('video7.py').read()
chrome=v7[v7.index('# ---------------- frame chrome'):v7.index('WL = 620')]
helpers=v7[v7.index('WL = 620'):v7.index('# ================= Wasserfolter shots')]
tail=v7[v7.index('def counter(t)'):]
v6s=open('v6_shots.py').read(); i=v6s.index('def stamp_red('); j=v6s.index('\n\n\n',i)
open('video19b.py','w').write(open('v19b_head.py').read()+'\n'+chrome+'\n'+helpers+'\n'+open('info.py').read()+'\n'+v6s[i:j]+'\n\n\n'+open('v19b_shots.py').read()+'\n'+tail)
