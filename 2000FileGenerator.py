import os
import random
import datetime
import testeptTema
utilizatori=('Popel', 'Marinel', "Stefanel", 'Mihael', 'Titel', 'Maricel')
teste = ("beginA","beginB","beginVowel","beginCons", "isDefined", "isAllowed", "isNaspa", "isGame", "isPokemon",\
         "isSport", "isLonger10", "isShorter7", "isNumber", "isSite", "isUpper", "isLower", "beginU", "beginW", "beginP", "beginH"
)
with open('fisierNume.txt', 'r') as f:
    path='C:/temaPclp2_6'#change to desired path
    for cuvant in f:
        cuvant=cuvant.strip()
        cale=os.path.join(path,cuvant)
        if os.path.exists(cale):
            for i in os.listdir(cale):
                os.remove(os.path.join(cale,i))
            os.rmdir(cale)
        os.mkdir(cale)
        for i in range(20):
            cale2=os.path.join(cale,teste[i])
            with open(cale2,'w') as f1:
                functie=getattr(testeptTema, teste[i])
                print('Utilizator:'+random.choice(utilizatori), file=f1)
                print('Test:'+teste[i]+"-"+functie(cuvant),file=f1)
                print('Ora:', datetime.time(random.randint(0,23), random.randint(0,59)),\
                       'Data:', datetime.date(random.randint(2000,2026), random.randint(1,12), random.randint(1,28)),\
                          file=f1)
        
