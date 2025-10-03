#meie ülesanne  on luua lihtne vorm kasutaja andmete kontrollimiseks - nimelt kasutajanime ja parooli kontroll.


useranme = input ( "Palun sisesta oma kasutajanimi: " )
password = input ( "Palun sisesta oma parool: " )

""" if useranme == "user":
    if password == "1234":
        print ( "Tere tulemast!" )
    else:
        print ( "Vale kasutajanimi või parool!" )
else:
    print ( "Vale kasutajanimi või parool!" )
 """
#and
if useranme == "user" and password == "1234":
    print ( "Tere tulemast!" )
else:
    print ( "Vale kasutajanimi või parool!" )   
