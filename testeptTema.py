# beginA","beginB","beginVowel","beginCons", "isDefined", "isAllowed", "isNaspa", "isGame", "isPokemon",\
#          "isSport", "isLonger10", "isShorter7", "isNumber", "isSite", "isUpper", "isLower", "beginU", "beginW", "beginP"

defined=("variabila"
"lista"
"sir"
"fisier"
"folder"
"director"
"memorie"
"procesor"
"ecran"
"mouse"
"tastatura"
"aplicatie"
"joc"
"muzica"
"film"
"teatru"
"sport"
"fotbal"
"tenis"
"baschet"
"alergare"
"inot")

nuPermis=("joc", 'tastatura', 'sir', 'film')
eNaspa=("creta, pix, mare, rau, masa, pere")
eJoc=("pokemon","joc", "star_wars")
eSport=("fotbal","baschet", "tenis", "sport", "alergat", "inot")
ePokemon="pokemon"

def beginA(cuvant):
    if cuvant[0] in "aA":
        return "da"
    else:
        return "nu"
def beginB(cuvant):
    if cuvant[0] in "bB":
        return "da"
    else:
        return "nu"
def beginVowel(cuvant):
    if cuvant[0] in "aeiouAEIOU":
        return "da"
    else:
        return "nu"
def beginCons(cuvant):
    if beginVowel(cuvant)=="da":
        return "nu"
    else:
        return "da"
def isDefined(cuvant):
    if cuvant in defined:
        return "da"
    else:
        return "nu"
def isAllowed(cuvant):
    if cuvant in nuPermis:
        return "nu"
    else:
        return "da"
def isNaspa(cuvant):
    if cuvant in eNaspa:
        return "da"
    else:
        return "nu"
def isGame(cuvant):
    if cuvant in eJoc:
        return "da"
    else:
        return "nu"
def isPokemon(cuvant):
    if cuvant==ePokemon:
        return "da"
    else:
        return "nu"
def isSport(cuvant):
    if cuvant in eSport:
        return "da"
    else:
        return "nu"
def isLonger10(cuvant):
    if len(cuvant)>10:
        return "da"
    else:
        return "nu"
def isShorter7(cuvant):
    if len(cuvant)<7:
        return "da"
    else:
        return "nu"
def isNumber(cuvant):
    if cuvant.isdecimal():
        return "da"
    else:
        return "nu"
def isSite(cuvant):
    if cuvant.startswith("www."):
        return "da"
    else:
        return "nu"
def isLower(cuvant):
    if cuvant[0].islower():
        return "da"
    else:
        return "nu"
def isUpper(cuvant):
    if isLower(cuvant):
        return "nu"
    else:
        return "da"
def beginU(cuvant):
    if cuvant[0] in "uU":
        return "da"
    else:
        return "nu"
def beginW(cuvant):
    if cuvant[0] in "wW":
        return "da"
    else:
        return "nu"
def beginP(cuvant):
    if cuvant[0] in "pP":
        return "da"
    else:
        return "nu"
def beginH(cuvant):
    if cuvant[0] in "hH":
        return "da"
    else:
        return "nu"