'''Capitalize funksiyasi'''


##def capitalize ( a ):
##    s = ''
##    t = False
##    for i in range ( len ( a ) ):
##        chrr = a [i]
##        if not t and ( ( 'a' <= chrr <= 'z' ) or ( 'A' <= chrr <= 'Z' ) ):
##
##            if 'a' <= chrr <= 'z':
##                s += chr ( ord ( chrr ) - 32 )
##            else:
##                s += chrr
##            t = True
##        else:
##
##            if 'A' <= chrr <= 'Z':
##                s += chr ( ord ( chrr ) + 32 )
##            else:
##                s += chrr
##    return s
##                
##        
##    
##sentence = input('Enter a sentence: ')
##print ( capitalize ( sentence ) )
##


'''Swap case funksiyasi'''


##def swap_case ( a ):
##    s = ''
##    for i in a:
##        if 'a' <= i <= 'z'  or 'A' <= i <= 'Z':
##            if 'a' <= i <= 'z':
##                s += chr ( ord ( i ) - 32 )
##            elif 'A' <= i <= 'Z':
##                s += chr ( ord ( i ) + 32 )
##        else:
##            s += i
##        
##    return s
##
##sentence = input('Enter a sentence: ')
##print ( swap_case ( sentence ) )
                


'''My Title funksiyasi'''

##
##def my_title ( a ):
##    s = ''
##    t = 0
##    i = 0
##    while i < len ( a ) :
##        if t == 0 and ( 'a' <= a [i] <= 'z'  or 'A' <= a [i] <= 'Z' ):
##            if 'a' <= a [i] <= 'z':
##                s += chr ( ord ( a [i] ) - 32 )
##            else:
##                s += a [i]
##            t = 1
##        elif ('a' <= a [i] <= 'z')  or ('A' <= a [i] <= 'Z'):
##            if 'A' <= a [i] <= 'Z':
##                s += chr ( ord ( a [i] ) + 32 )
##            else:
##                s += a [i]
##        else:
##            s += a [i]
##            t = 0
##        i += 1
##    return s
##
##sentence = input('Enter a sentence: ')
##print ( my_title ( sentence ) )
            
                


'''Isalpha funksiyasi'''


##def len1 ( a ):
##    s = 0
##    for i in a:
##        s += 1
##    return s
##
##
##def isalpha ( a ):
##    s = 0
##    for i in a:
##        if 'a' <= i <= 'z' or 'A' <= i <= 'Z':
##            s += 1
##    if len1 ( a ) == s:
##        return True
##    return False
##
##sentence = input('Enter a sentence: ')
##print ( isalpha ( sentence ) )

        

'''Isdigit funksiyasi'''


##def len1 ( a ):
##    s = 0
##    for i in a:
##        s += 1
##    return s
##
##def isdigit ( a ):
##    s = 0
##    for i in a:
##        if '0' <= i <= '9':
##            s += 1
##    if len1 ( a ) == s:
##        return True
##    return False
##
##sentence = input('Enter a sentence: ')
##print ( isdigit ( sentence ) )
##print ( sentence.isdigit () )




'''Islower funksiyasi'''


##def len1 ( a ):
##    s = 0
##    for i in a:
##        s += 1
##    return s
##
##def islower ( a ):
##    s = 0
##    for i in a:
##        if 'a' <= i <= 'z' or i == ' ':
##            s += 1
##    if len1 ( a ) == s:
##        return True
##    return False
##
##sentence = input('Enter a sentence: ')
##print ( islower ( sentence ) )
##print ( sentence.islower () )



'''Count funksiyasi'''

##def len1 ( a ):
##    s = 0
##    for i in a:
##        s += 1
##    return s
##
##
##def count ( a, b ):
##    n = len1 ( a )
##    m = len1 ( b )
##    t = 0
##    i = 0
##    while i <= n - m:
##        if a [i : i + m] == b:
##            t += 1
##            i += m
##        else:
##            i += 1
##    return t
##        
##   
##
##
##
##cumle = input('Cumle daxil edin: ')
##sayilan = input('Cumlede sayilacaq simvol(lar)i daxil edin: ')
##print( count ( cumle , sayilan ) )
##print( cumle . count ( sayilan ) )



'''Replace funksiyasi'''

##def len1 ( a ):  # simvollari sayir
##    s = 0
##    for i in a:
##        s += 1
##    return s
##
##def count ( a, b ):   # bu funksiya a setrindeki b ardicilliqini sayir
##    n = len1 ( a )
##    m = len1 ( b )
##    t = 0
##    i = 0
##    while i <= n - m:
##        if a [i : i + m] == b:
##            t += 1
##            i += m
##        else:
##            i += 1
##    return t
##
##def replace ( a, b, c, t = -1 ): # replace edir
##    s = ''
##    m = len1 ( a )
##    n = len1 ( b )
##    i = 0
##    say = 0
##    if b == '':
##        return a
##    while i <= m - n:
##        if a [i : i + n] == b and  say < t:
##            s += c
##            i += n
##            say += 1
##        else:
##            s += a [i]
##            i += 1
##    s += a [i:]
##    return s
##
##cumle = input('Cumle daxil edin: ')
##soz = input('Yeni setir ile evez olunacaq simvollari daxil edin: ')
##yeni = input('Yeni setri daxil edin: ')
##say = input('Nece denesi evez olunacaqsa, daxil edin: ')  #say evez etmek istediyimiz simvollarin nece denesini evez etmek istediyimizi gosterir.
##s = 0                                                     # Replace() funksiyasinda istesek bunu daxil ede bilirik.
##if say == '':
##    say = count(cumle , soz)      # Burada say i daxil etmesek xeta vermesin deye sert vermisik. Say i daxil etmesek proqram basa dusur ki, butun hamisini evez etmelidi
##else:
##    for i in say:
##        if '0' <= i <= '9':       # meselen 'ababab' de 'ab' lerin hamisini 'c' ile evezlesin deyirikse, say a hec ne daxil etmirik
##            s += 1                 # Amma sadece 2 dene 'ab' ni deyissin deyirikse, say a 2 daxil edirik
##    if s == len1 ( say ):         # Amma say ucun input demisik. Eger herf daxil etsek error vermemelidi. Bunun ucun for dovru ile onun eded olub olmamasini yoxladiq
##        say = int ( say )
##    else:
##        print('Eded daxil edin!')
##
##    
##
##print( replace ( cumle, soz, yeni, say ) )
##print( cumle . replace ( soz , yeni, say ) )
        
    
    































