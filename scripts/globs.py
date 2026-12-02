#!/usr/bin/python3
ATLANTSOLIA = 'Atlantsolía'
COSTCO = 'Costco Iceland'
N1 = 'N1'
OLIS = 'Olís'
OB = 'ÓB'
SKELJUNGUR = 'Skeljungur'
ORKAN = 'Orkan'


class PRICETYPE:
    INDIVIDUAL = 0
    GLOBAL = 1


ATLANTSOLIA_LOCATION_RELATION = {
    'Akureyri Baldursnes': 'ao_000',
    'Akureyri Baldursnes': 'ao_000',
    'Akureyri Glerártorg': 'ao_001',
    'Bíldshöfði': 'ao_002',
    'Borgarnes': 'ao_003',
    'Búðarkór': 'ao_004',
    'Egilsstaðir': 'ao_005',
    'Hafnarfjarðarhöfn': 'ao_006',
    'Hveragerði': 'ao_007',
    'Kaplakriki': 'ao_008',
    'Kópavogsbraut': 'ao_009',
    'Mosfellsbær': 'ao_010',
    'Njarðvík': 'ao_011',
    'Öskjuhlíð': 'ao_012',
    'Öskjuhlíð': 'ao_012',
    'Selfoss': 'ao_013',
    'Selfoss': 'ao_013',
    'Skeifan': 'ao_014',
    'Skemmuvegi': 'ao_015',
    'Skemmuvegur': 'ao_015',
    'Skúlagata': 'ao_016',
    'Sprengisandur': 'ao_017',
    'Stykkishólmur': 'ao_018',
    'Starengi': 'ao_019',
    'Kirkjustétt': 'ao_020',
    'Knarrarvogur': 'ao_021',
    'Kjalarnes': 'ao_022',
    'Háaleiti': 'ao_023',
    'Stapabraut': 'ao_024',
}
# Atlantsolia declared one (then two, and now three) of its stations to be without discount,
# on their site that station is marked with a star (*) and the following comment at the bottom:
# "* Engir afslaettir gilda"
ATLANTSOLIA_DISCOUNTLESS_STATIONS = [
    'ao_000', 'ao_001', 'ao_003', 'ao_004', 'ao_008', 'ao_009', 'ao_012', 'ao_013', 'ao_016',
    'ao_017',
]

# https://www.olis.is/vinahopur
OLIS_MINIMUM_DISCOUNT = 10
OLIS_LOCATION_RELATION = {
    'Borgarnes': 'ol_017',
    'Akureyri': 'ol_014',
    'Akranes Esjubraut': 'ol_012',
    'Álfheimar': 'ol_001',
    'Ánanaust': 'ol_002',
    'Garðabær': 'ol_004',
    'Gullinbrú': 'ol_005',
    'Hella': 'ol_021',
    'Hornafjörður': 'ol_024',
    'Húsavík': 'ol_023',
    'Langitangi': 'ol_009',
    'Mjódd': 'ol_000',
    'Neskaupstaður': 'ol_028',
    'Norðlingaholt': 'ol_010',
    'Reyðarfjörður': 'ol_030',
    'Selfoss': 'ol_032',
    'Siglufjörður': 'ol_033',
    'Sæbraut': 'ol_011',
    'Hrauneyjar': 'ol_022',
}
OB_MINIMUM_DISCOUNT = 10
OB_LOCATION_RELATION = {
    'Akranes Esjubraut': 'ob_000',
    'Esjubraut': 'ob_000',
    'Akureyri Hlíðarbraut': 'ob_001',
    'Hlíðarbraut Aku (lægsta verð ÓB, engir afslættir gilda)': 'ob_001',
    'Akureyri Hlíðarbraut (lægsta verð ÓB, engir afslættir gilda)': 'ob_001',
    'Akureyri': 'ob_001',
    'BSÓ Aku': 'ob_002',
    'Akureyri BSÓ': 'ob_002',
    'Arnarsmári': 'ob_003',
    'Arnarsmára': 'ob_003',
    'Arnarsmára (lægsta verð ÓB, engir afslættir gilda)': 'ob_003',
    'Barðastaðir': 'ob_004',
    'Bæjarlind': 'ob_010',
    'Bæjarlind (lægsta verð ÓB, engir afslættir gilda)': 'ob_010',
    'Fjarðarkaup': 'ob_012',
    'Fjarðarkaup (lægsta verð ÓB, engir afslættir gilda)': 'ob_012',
    'Borgarnes': 'ob_009',
    'Borgarnes (lægsta verð ÓB, engir afslættir gilda)': 'ob_009',
    'Aðalgötu 60': 'ob_035',
    'Keflavíkurflugvöllur': 'ob_035',
    'Bíldshöfða': 'ob_006',
    'Blönduós': 'ob_007',
    'Bolungarvík': 'ob_008',
    'Eyrarbakki': 'ob_011',
    'Grindavík': 'ob_014',
    'Grundartanga': 'ob_015',
    'Grundartangi': 'ob_015',
    'Hólmavík': 'ob_016',
    'Húsavík': 'ob_017',
    'Ísafjörður': 'ob_018',
    'Kirkjubæjarklaustur': 'ob_019',
    'Landvegamót': 'ob_020',
    'Laugabakki': 'ob_036',
    'Laugarbakki': 'ob_036',
    'Melabraut': 'ob_021',
    'Minni Borg': 'ob_022',
    'Neskaupstaður': 'ob_023',
    'Njarðvík': 'ob_024',
    'Reyðarfjörður': 'ob_026',
    'Selfoss': 'ob_027',
    'Selfossi (lægsta verð ÓB, engir afslættir gilda)': 'ob_027',
    'Selfoss (lægsta verð ÓB, engir afslættir gilda)': 'ob_027',
    'Stykkishólmur': 'ob_030',
    'Suðurhella': 'ob_031',
    'Varmahlíð': 'ob_034',
    'Klettur, Vestm.eyjum': 'ob_032',
    'Vestmannaeyjum': 'ob_032',
    'Þorlákshöfn': 'ob_033',
    'Vík': 'ob_037',
    'Sjafnargötu, Aku': 'ob_038',
    'Sjafnargötu, Akureyri': 'ob_038',
    'Sauðárkókur': 'ob_039',
    'Sauðárkrókur': 'ob_039',
    'Sauðárkókur': 'ob_039',
    'Sauðárkrókur': 'ob_039',
    'Hamraborg': 'ob_040',
    'Hamraborg (lægsta verð ÓB, engir afslættir gilda)': 'ob_040',
    'Ferstikla': 'ob_041',
    'Klöpp': 'ob_042',
    'Klöpp (lægsta verð ÓB, engir afslættir gilda)': 'ob_042',
    'Ólafsfjörður': 'ob_044',
    'Skagaströnd': 'ob_045',
    'Akranes Suðurgötu': 'ob_046',
    'Fellabær': 'ob_047',
    'Arnarstapa': 'ob_078',
    'Arnarstapi': 'ob_078',
    'Básinn': 'ob_079',
    'Keflavík': 'ob_079',
    'Dalvík': 'ob_080',
    'ÓB Dalvík': 'ob_080',
    'Kjarnagata': 'ob_081',
    'Búðardalur': 'ob_082',
}
# OB has been playing the "random five stations of ours have minimum of 15 ISK discount", they
# shuffle the stations every month.
# In 2025-06 the stations are the following:
# https://www.ob.is
# * ÓB Húsavík (ob_017)
# * ÓB Vestmannaeyjum (ob_032)
# * ÓB Skagaströnd (ob_045)
# * ÓB Kirkjubæjarklaustur (ob_019)
# * ÓB Neskaupstaður (ob_023)
OB_EXTRA_DISCOUNT_STATIONS = ['ob_017', 'ob_032', 'ob_045', 'ob_019', 'ob_023']
OB_EXTRA_DISCOUNT_AMOUNT = 15
OB_EXTRA_DISCOUNT_UNTIL = '2025-06-30T23:59'
# OB discountless stations
OB_DISCOUNTLESS_STATIONS = [
    'ob_001', 'ob_003', 'ob_009', 'ob_010', 'ob_012', 'ob_027', 'ob_036', 'ob_040', 'ob_042'
]

ORKAN_LOCATION_RELATION = {
    'Dalvegur': 'or_000',
    'Gylfaflöt': 'or_001',
    'Klettagarðar': 'or_002',
    'Klettagörðum': 'or_002',
    'Kænan': 'or_003',
    'Kænunni': 'or_003',
    'Laugavegur': 'or_004',
    'Laugavegi': 'or_004',
    'Miklabraut': 'or_005',
    'Miklabraut Norður': 'or_005',
    'Miklubraut N': 'or_005',
    'Miklabraut við Lyfjaval': 'or_005',
    'Reykjavíkurvegur': 'or_006',
    'Hafnarfjörður, Reykjavíkurvegi': 'or_006',
    'Skógarhlíð': 'or_007',
    'Suðurströnd': 'or_008',
    'Austurströnd': 'or_008',
    'Egilsstaðir, Fagradalsbraut': 'or_009',
    'Egilsstöðum, Fagrad.': 'or_009',
    'Fagradalsbraut, Egilsstaðir': 'or_009',
    'Fagradalsbraut Egilsstaðir': 'or_009',
    'Eskifjörður': 'or_010',
    'Eskifirði': 'or_010',
    'Fáskrúðsfjörður': 'or_011',
    'Fáskrúðsfirði': 'or_011',
    'Hallormsstaður': 'or_012',
    'Hallormsstað': 'or_012',
    'Neskaupstaður': 'or_013',
    'Neskaupstað': 'or_013',
    'Reyðarfjörður': 'or_014',
    'Reyðarfirði': 'or_014',
    'Seyðisfjörður': 'or_015',
    'Seyðisfirði': 'or_015',
    'Skjöldólfsstaðir': 'or_016',
    'Skjöldólfsstöðum': 'or_016',
    'Skjöldólfsstaður': 'or_016',
    'Árskógssandur': 'or_017',
    'Árskógssandi': 'or_017',
    'Furuvellir': 'or_018',
    'Furuvellir, Akureyri': 'or_018',
    'Furuvellir Akureyri': 'or_018',
    'Furuvöllum': 'or_018',
    'Húsavík': 'or_019',
    'Hvammstangi': 'or_020',
    'Hvammstanga': 'or_020',
    'Mýrarvegur': 'or_021',
    'Mýrarvegi': 'or_021',
    'Mýrarvegur, Akureyri': 'or_021',
    'Mýrarvegur Akureyri': 'or_021',
    'Mývatn': 'or_022',
    'Mývatni': 'or_022',
    'Sauðárkrókur': 'or_023',
    'Sauðárkrók': 'or_023',
    'Bíldudalur': 'or_024',
    'Bíldudal': 'or_024',
    'Bolungarvík': 'or_025',
    'Ísafjörður': 'or_026',
    'Ísafirði': 'or_026',
    'Súðavík': 'or_027',
    'Akranesi Skagabraut': 'or_028',
    'Skagabraut, Akranes': 'or_028',
    'Skagabraut Akranes': 'or_028',
    'Borgarnes': 'or_029',
    'Borgarnesi': 'or_029',
    'Grundarfjörður': 'or_030',
    'Grundarfirði': 'or_030',
    'Hreðavatnsskáli': 'or_031',
    'Hreðavatnsskála': 'or_031',
    'Húsafell': 'or_032',
    'Húsafelli': 'or_032',
    'Ólafsvík': 'or_033',
    'Stykkishólmur': 'or_034',
    'Stykkishólmi': 'or_034',
    'Grindavík': 'or_035',
    'Keflavíkurflugvöllur': 'or_036',
    'Leifsstöð': 'or_036',
    'FLE': 'or_036',
    'Reykjanesbær': 'or_037',
    'Fitjar': 'or_037',
    'Fitjum': 'or_037',
    'Njarðvík': 'or_037',
    'Sandgerði': 'or_038',
    'Freysnes': 'or_039',
    'Freysnesi': 'or_039',
    'Hvolsvöllur': 'or_040',
    'Hvolsvelli': 'or_040',
    'Selfoss': 'or_041',
    'Stokkseyri': 'or_042',
    'Úthlíð': 'or_043',
    'Vestmannaeyjar': 'or_044',
    'Vestmannaeyjum': 'or_044',
    'Vík í Mýrdal': 'or_045',
    'Þorlákshöfn': 'or_046',
    'Birkimelur': 'or_047',
    'Birkimel': 'or_047',
    'Bústaðavegur': 'or_048',
    'Kleppsvegur': 'or_049',
    'Kleppsvegi': 'or_049',
    'Smárinn': 'or_050',
    'Hagasmári': 'or_050',
    'Hagasmára': 'or_050',
    'Suðurfell': 'or_051',
    'Vesturlandsvegur': 'or_052',
    'Vesturlandsvegi': 'or_052',
    'Hörgárbraut': 'or_053',
    'Hörgárbraut, Akureyri': 'or_053',
    'Hörgárbraut Akureyri': 'or_053',
    'Hveragerði, Austurmörk': 'or_054',
    'Hveragerði Austurmörk': 'or_054',
    'Austurmörk, Hveragerði': 'or_054',
    'Austurmörk Hveragerði': 'or_054',
    'Garðabær': 'or_055',
    'Garðabæ': 'or_055',
    'Miklabraut v. Kringluna': 'or_056',
    'Miklabraut við Kringlu': 'or_056',
    'Miklubraut suður': 'or_056',
    'Eiðistorg': 'or_057',
    'Eiðistorgi': 'or_057',
    'Skemmuvegur': 'or_058',
    'Skemmuvegi': 'or_058',
    'Spöngin': 'or_059',
    'Spönginni': 'or_059',
    'Egilsstaðir, Miðvangi': 'or_060',
    'Egilsstöðum, Miðvangi': 'or_060',
    'Miðvangur, Egilsstaðir': 'or_060',
    'Miðvangur Egilsstaðir': 'or_060',
    'Akranesi Smiðjuvöllum': 'or_062',
    'Smiðjuvellir, Akranes': 'or_062',
    'Smiðjuvellir Akranes': 'or_062',
    'Hveragerði, Sunnumörk': 'or_063',
    'Hveragerði Sunnumörk': 'or_063',
    'Sunnumörk, Hveragerði': 'or_063',
    'Sunnumörk Hveragerði': 'or_063',
    'Hraunbær': 'or_064',
    'Hraunbæ': 'or_064',
    'Baulan': 'or_065',
    'Baula': 'or_065',
    'Baulu': 'or_065',
    'Fellsmúli': 'or_066',
    'Fellsmúla': 'or_066',
    'Salavegur': 'or_067',
    'Salavegi': 'or_067',
    'Vatnagarðar': 'or_068',
    'Vatnagörðum': 'or_068',
    'Stekkjabakki': 'or_069',
    'Stekkjarbakki': 'or_069',
    'Stekkjarbakka': 'or_069',
    'Hæðarsmári': 'or_070',
    'Hæðarsnári': 'or_070',
    'Hæðasmári': 'or_070',
    'Hæðarsmára': 'or_070',
    'Möðrudalur': 'or_071',
    'Möðrudal': 'or_071',
    'Hella': 'or_072',
    'Hellu': 'or_072',
    'Einhella': 'or_073',
    'Lambhagavegur': 'or_074',
}
ORKAN_DISCOUNTLESS_STATIONS = [
    'or_000', 'or_006', 'or_007', 'or_018', 'or_021', 'or_029', 'or_041', 'or_048', 'or_049',
    'or_051', 'or_053', 'or_067', 'or_073'
]
# Orkan has a default 10 ISK discount with Orkan keychain
# See: https://www.orkan.is/afslaettir/
ORKAN_MINIMUM_DISCOUNT = 12.0

# Atlantsolía has changed their discount system to mirror Orkan, this discount
# system is called "MEIRA FYRIR ÞIG".
# https://www.atlantsolia.is/daelulykill/afslattur-og-avinningur/
# MEIRA FYRIR ÞIG discount info:
# 0-49,99L   [  5 ISK ] + [ 2 ISK on your personal station] = [  7 ISK ]
# 50-149,99L [  7 ISK ] + [ 2 ISK on your personal station] = [  9 ISK ]
# 150L       [ 10 ISK ] + [ 2 ISK on your personal station] = [ 12 ISK ]
# The default discount, available to all who have the Atlantsolía pump key, and
# regardless of station, is 5 ISK.
# Additionally they provide an extra 2 ISK discount on a single station of your
# personal choice.
# Source:
# https://www.atlantsolia.is/daelulykill/afslattur-og-allskonar/
ATLANTSOLIA_MINIMUM_DISCOUNT = 11.0

# N1 offers discount of minimum 10 ISK and 2 N1 points per liter according to the following page:
# https://www.n1.is/n1-kortid/
# -----------------------------------------------------------------------------------------------
# Discounts vary between individual customers based on various connections, info on minimum
# discount was unfortunately not stated on the N1 website but was received/confirmed via email
# communication.
# -----------------------------------------------------------------------------------------------
N1_MINIMUM_DISCOUNT = 10.0
N1_LOCATION_RELATION = {
    '60': 'n1_000',  # Ártúnshöfða
    '1154': 'n1_001',  # Bíldshöfða
    '130': 'n1_002',  # Gagnvegi
    '70': 'n1_003',  # Háholt Mosfellsbæ
    '40': 'n1_004',  # Borgartúni
    '1155': 'n1_005',  # Fossvogi
    '80': 'n1_006',  # Stórahjalla Kóp.
    '110': 'n1_007',  # Lækjargötu Hfn.
    '200': 'n1_008',  # Hringbraut
    '30': 'n1_011',  # Reykjavíkurvegi Hfn
    '2220': 'n1_012',  # Akranesi, Skútan
    '2341': 'n1_013',  # Borgarnesi
    '4860': 'n1_014',  # Staðarskáli
    '4931': 'n1_015',  # Blönduósi
    '5110': 'n1_016',  # Ábæ Sauðárkróki
    '4120': 'n1_017',  # 4120 # Ísafirði
    '5740': 'n1_018',  # Veganesti Akureyri
    '5720': 'n1_019',  # Leiruvegi Akureyri
    '6120': 'n1_020',  # 6120 Naustagili Húsavík
    '7170': 'n1_021',  # Egilsstöðum
    '7741': 'n1_022',  # Vesturbraut Höfn
    '8210': 'n1_023',  # 8210 Hvolsvelli
    '8420': 'n1_024',  # Selfossi - Fossnesti
    '90': 'n1_025',  # Hveragerði
    '9110': 'n1_026',  # Hafnargötu
    '220': 'n1_027',  # Ásvöllum
    '7015': 'n1_028',  # Eskifirði Sjálfsali
    '2325': 'n1_029',  # Reykholti sjálfsali
    '515': 'n1_030', # Breiðablik
    '2415': 'n1_031',  # Hellissandi sjálfsali
    '2625': 'n1_032',  # Grundarfirði sjálfs.
    '2915': 'n1_033',  # Búðardal sjálfsali
    '3110': 'n1_034', # Bjarkarlundi sjálfs.
    '3145': 'n1_035',  # Reykhólum sjálfsali
    '3615': 'n1_036',  # Patreksfirði sjálfs.
    '3625': 'n1_037',  # Tálknafirði sjálfsali
    '3815': 'n1_038',  # Þingeyri sjálfsali
    '4025': 'n1_039',  # Flateyri sjálfsali
    '4215': 'n1_040',  # Norðurfirði sjálfsali
    '4750': 'n1_041',  # Drangsnesi sjálfsali
    '4515': 'n1_042',  # Hólmavík sjálfsali
    '5220': 'n1_043',  # Hofsósi
    '6015': 'n1_044',  # Grenivík sjálfsali
    '6145': 'n1_046',  # Fosshóli sjálfsali
    '6185': 'n1_047',  # Laugum Reykjadal
    '6215': 'n1_048',  # Kópaskeri
    '6235': 'n1_049',  # Ásbyrgi sjálfsali
    '6310': 'n1_050',  # Raufarhöfn
    '6415': 'n1_051',  # Þórshöfn
    '6425': 'n1_052',  # Bakkafirði
    '5620': 'n1_053',  # Dalvík
    '6615': 'n1_054',  # Vopnafirði
    '6715': 'n1_055',  # Borgarfirði Eystri
    '7410': 'n1_056',  # Stöðvarfirði sjálfs.
    '7425': 'n1_057',  # Breiðdalsvík sjálfs.
    '7611': 'n1_058',  # Djúpavogi
    '7735': 'n1_060',  # Fagurhólsmýri sjálfs.
    '8055': 'n1_061',  # Skaftárskála (Kirkjubæjarkl.)
    '8035': 'n1_062',  # Víkurskála (Vík í Mýrdal)
    '8125': 'n1_063',  # Vestmannaeyjum Friðarhöfn
    '8455': 'n1_064',  # Árnesi sjálfsali
    '8490': 'n1_065',  # Flúðum sjálfsali
    '8486': 'n1_066',  # Geysi Haukadal
    '8415': 'n1_067',  # Brautarhóli sjálfsali
    '8481': 'n1_068',  # Laugarvatni sjálfs.
    '8920': 'n1_069',  # Grindavík sjálfsali
    '8950': 'n1_070',  # 8950 Sandgerði sjálfsali
    '9145': 'n1_071',  # Garði
    '9155': 'n1_072',  # Vogum
    '7145': 'n1_073',  # Reyðarfirði sjálfsali
    '5710': 'n1_074',  # Tryggvabr. Akureyri
    '2515': 'n1_075',  # Ólafsvík sjálfsali
    '3535': 'n1_076',  # Flókalundi sjálfsali
    '225': 'n1_079',  # Norðlingaholti
    '4835': 'n1_080',  # Víðihlíð sjálfsali
    '410': 'n1_081',  # Lindum
    '230': 'n1_082',  # Norðurhella
    '8028': 'n1_085',  # Flugvellir 27
    '308': 'n1_086',  # Fiskislóð
    '417': 'n1_087',  # Akranes Elínarvegur
    '4128': 'n1_088',  # Reykjanesi (Reykjarfjörður)
}
# discountless stations are now declared in N1 data endpoint
# N1_DISCOUNTLESS_STATIONS = ['n1_011', 'n1_074', 'n1_081', 'n1_082', 'n1_079', 'n1_086']

BROWSERS_UA = [
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/74.0.3729.169 Safari/537.36'),
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.97 Safari/537.36'),
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:70.0) Gecko/20100101 Firefox/70.0',
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/77.0.3865.120 Safari/537.36'),
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.87 Safari/537.36'),
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.70 Safari/537.36'),
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_1) AppleWebKit/605.1.15 (KHTML, like Gecko)'
     ' Version/13.0.3 Safari/605.1.15'),
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.108 Safari/537.36'),
    'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:70.0) Gecko/20100101 Firefox/70.0',
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15) AppleWebKit/605.1.15 (KHTML, like Gecko)'
     ' Version/13.0.2 Safari/605.1.15'),
    ('Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.97 Safari/537.36'),
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_14_6) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.70 Safari/537.36'),
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/70.0.3538.102 Safari/537.36 Edge/18.18362'),
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_14_6) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.97 Safari/537.36'),
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_1) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.97 Safari/537.36'),
    'Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:70.0) Gecko/20100101 Firefox/70.0',
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_14_6) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.87 Safari/537.36'),
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/77.0.3865.90 Safari/537.36'),
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.14; rv:70.0) Gecko/20100101 Firefox/70.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:69.0) Gecko/20100101 Firefox/69.0',
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_14_6) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/77.0.3865.120 Safari/537.36'),
    'Mozilla/5.0 (Windows NT 10.0; rv:68.0) Gecko/20100101 Firefox/68.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:70.0) Gecko/20100101 Firefox/70.0',
    ('Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/77.0.3865.120 Safari/537.36'),
    ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_1) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/78.0.3904.87 Safari/537.36'),
    ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
     ' Chrome/76.0.3809.100 Safari/537.36'),
    ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.97'
     ' Safari/537.36')
]

BOT_UA = 'Mozilla/5.0 (compatible; Googlebot/2.1;+http://www.google.com/bot.html)'
NO_MASK_UA = 'gasvaktin'

BAD_AUTOPRICES_CHANGES = [
    {
        'timestamp_text': '2017-04-06T09:38',
        'commit_hash': 'a0783100209f0cf43b28271e3433c2c56c650447',
        'note': 'N1 bad change (23.5 ISK up and down)'
    },
    {
        'timestamp_text': '2017-06-15T23:15',
        'commit_hash': '821ccc907fec62415cc6d57f93d953205fd4d331',
        'note': 'Dælan diesel changed for a short time to N1 price and back'
    },
    {
        'timestamp_text': '2017-07-13T08:30',
        'commit_hash': 'fbf5eb81cbca3ed2091280b6cb6746975d309616',
        'note': 'Orkan bad change (down to Orkan X like price and back up)'
    },
    {
        'timestamp_text': '2017-10-25T21:45',
        'commit_hash': 'ab4f01ccbe5486adc1ee838a892344035d4cc86b',
        'note': 'Dælan diesel changed for a short time to N1 price and back'
    },
    {
        'timestamp_text': '2017-10-27T11:30',
        'commit_hash': 'f5439ce43ae49d5926a48a9be52888d56075c8f1',
        'note': 'Dælan diesel changed for a short time to N1 price and back'
    },
    {
        'timestamp_text': '2017-10-27T16:00',
        'commit_hash': 'b050ad1a673223f5a2fe2993997041614484855f',
        'note': 'slight price log where Dælan diesel was still wrong'
    },
    {
        'timestamp_text': '2018-01-11T11:00',
        'commit_hash': '5c031c459ada0b95347da63c9e33d83954a8e609',
        'note': 'Orkan bad change (~100 ISK down and back up)'
    },
    {
        'timestamp_text': '2023-06-15T23:00',
        'commit_hash': 'b1b0a413303de2aef7bf37b711576a116a4b45bd',
        'note': 'N1 zero prices'
    },
    {
        'timestamp_text': '2023-06-16T04:15',
        'commit_hash': '0bebbe40af1d3515700064b962a1e3fc218094a7',
        'note': 'N1 zero prices'
    },
    {
        'timestamp_text': '2023-06-19T10:45',
        'commit_hash': 'fc44024f3191112961f30c39d9783865b553b0cb',
        'note': 'Orkan 10th low price (30.6 instead of 306)'
    },
    {
        'timestamp_text': '2023-07-07T18:00',
        'commit_hash': 'fbaca0f17e1b467fe0981f1a9d2d33eca0d40ef6',
        'note': 'N1 zero prices'
    },
    {
        'timestamp_text': '2025-03-07T09:15',
        'commit_hash': 'e34bfdd51841cf2d0fe25efc7905cc96224ce497',
        'note': 'Olís bad price change entry (comma off by one)'
    },
    {
        'timestamp_text': '2025-03-07T09:30',
        'commit_hash': '0a3aea8d538125a44da99321659ceb36fd8eb6ca',
        'note': 'Olís bad price change entry (comma off by one)'
    },
    {
        'timestamp_text': '2025-03-07T09:45',
        'commit_hash': '41002492e85fcdbbd98ab7e4c2c208856c045a74',
        'note': 'Olís bad price change entry (comma off by one)'
    },
    {
        'timestamp_text': '2025-03-07T10:00',
        'commit_hash': 'a2ee262e2836731293ad45595e870f620a3d3776',
        'note': 'Olís bad price change entry (comma off by one, comma fixed but price still wrong)'
    }
]
