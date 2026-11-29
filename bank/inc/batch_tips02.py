# inc tips 02 (29 Nov), theme="tip", as duo3d scenes. Facts only from topics.FACTS_INC. No amounts, no promises.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_INCUBATION, CTA_SCHEME = topics.CTA_INCUBATION, topics.CTA_SCHEME

duo('ibt002', 'grant_hunt', 'A', 'akshaya', 'ഗ്രാന്റ് അപേക്ഷയിൽ\n"സ്വന്തം വിഹിതം"\nഎന്ന കോളം', [('A', 'wide', 'രമേശേട്ടാ, ഗ്രാന്റ് ഫോമിൽ മാർജിൻ മണി എന്ന് ഒരു കോളം. അത് എന്താ?'), ('V', 'V', 'സുധേ, പദ്ധതിയിൽ ഫൗണ്ടർ സ്വന്തമായി ഇടേണ്ട പങ്ക്. ഗ്രാന്റ് മുഴുവൻ ചെലവും വഹിക്കില്ല.'), ('A', 'A', 'അത് എപ്പോൾ ഒരുക്കണം?'), ('V', 'V', 'അപേക്ഷിക്കും മുമ്പേ. എത്ര വേണമെന്ന് ആ സ്കീമിന്റെ ഔദ്യോഗിക നിബന്ധനയിൽ നോക്കുക.'), ('A', 'wide', 'സ്വന്തം പങ്ക് ഇല്ലാതെ ഗ്രാന്റ് പദ്ധതി ഓടില്ല.')],
 'സ്വന്തം പങ്ക് ആദ്യം\nഒരുക്കൂ', CTA_SCHEME, theme='tip',
 cap_ml='മാർജിൻ മണി: ഗ്രാന്റ് പദ്ധതിയിൽ ഫൗണ്ടർ സ്വന്തമായി ഇടേണ്ട പങ്ക്. എത്രയെന്ന് സ്കീമിന്റെ ഔദ്യോഗിക നിബന്ധനയിൽ നോക്കി അപേക്ഷിക്കും മുമ്പേ ഒരുക്കൂ. നിങ്ങളുടെ പങ്ക് റെഡിയാണോ?',
 cap_en="Margin money is the founder's own share in a grant-funded project; the grant won't cover everything. Check how much on the scheme's official conditions and keep it ready before you apply. Is your share ready?",
 cap_mg='Margin money: grant padhathiyil founder swanthamaayi idenda pank. Ethrayennu scheme-inte official nibandhanayil nokki apekshikkum mumpe orukku. Ningalude pank ready aano?')

duo('ibt003', 'grant_received', 'B', 'photocopy', 'ഗ്രാന്റ് ബില്ലുകൾ\nഒരു കവറിൽ.\nകവർ കാണാനില്ല', [('V', 'wide', 'അശ്വതീ, യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റിന് ബില്ലുകൾ വേണം. ഞാൻ ഇട്ട കവർ കാണാനില്ല!'), ('A', 'A', 'ഉണ്ണീ, ഇനി മുതൽ ഒരു ചെറിയ ശീലം. ഗ്രാന്റ് ചെലവ് മാത്രം ഒരു അക്കൗണ്ടിൽ നിന്ന്.'), ('V', 'V', 'ബില്ലുകൾ?'), ('A', 'A', 'വാങ്ങിയ ദിവസം തന്നെ സ്കാൻ ചെയ്ത് ഒരു ഫോൾഡറിൽ. മാസം തോറും ചെലവ് പട്ടിക.'), ('V', 'wide', 'അടുത്ത ഗഡു ചോദിക്കുമ്പോൾ എല്ലാം റെഡി.')],
 'ബിൽ അന്ന് തന്നെ\nസ്കാൻ ചെയ്യൂ', CTA_SCHEME, theme='tip',
 cap_ml='ഗ്രാന്റ് ചെലവുകൾ ഒരു അക്കൗണ്ടിൽ നിന്ന് മാത്രം, ബില്ലുകൾ അന്ന് തന്നെ സ്കാൻ ചെയ്ത് ഒരു ഫോൾഡറിൽ, മാസം തോറും ചെലവ് പട്ടിക. യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും അടുത്ത ഗഡുവും എളുപ്പം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Unni lost the envelope with his grant bills just before the utilisation certificate. Pay grant costs from one account, scan each bill the day you get it, and keep a monthly expense list. The next tranche gets easier. Save this.",
 cap_mg='Grant chelavukal oru account-il ninnu maathram, bills annu thanne scan cheythu oru folder-il, maasam thorum chelavu pattika. Utilisation certificate-um adutha gaduvum eluppam. Ithu save cheyyu.')

duo('ibt004', 'incubator_offer', 'A', 'canteen', 'ഇൻകുബേറ്റർ\nതിരഞ്ഞെടുക്കും മുമ്പ്\n3 ചോദ്യം', [('A', 'wide', 'അമലേ, മൂന്ന് ഇൻകുബേറ്ററുകൾ വിളിച്ചു. ഏത് എടുക്കും?'), ('V', 'V', 'ആതിരേ, മൂന്ന് ചോദ്യം. ഒന്ന്, അവർ എന്ത് തരും: സ്ഥലം, ലാബ്, മെന്റർ, ഇൻവെസ്റ്റർ ബന്ധം?'), ('A', 'A', 'രണ്ട്?'), ('V', 'V', 'ഇക്വിറ്റി ചോദിക്കുന്നുണ്ടോ. മൂന്ന്, നിന്റെ മേഖലയിൽ അവർക്ക് പരിചയമുണ്ടോ.'), ('A', 'wide', 'സർക്കാർ, കോളേജ്, കോർപ്പറേറ്റ്, പ്രൈവറ്റ്: തരം അനുസരിച്ച് നിബന്ധനയും മാറും.')],
 'പേരല്ല,\nകിട്ടുന്നത് നോക്കൂ', CTA_INCUBATION, theme='tip',
 cap_ml='ഇൻകുബേറ്റർ തിരഞ്ഞെടുക്കും മുമ്പ് 3 ചോദ്യം: എന്ത് തരും, ഇക്വിറ്റി ചോദിക്കുന്നുണ്ടോ, നിങ്ങളുടെ മേഖലയിൽ പരിചയമുണ്ടോ. സർക്കാർ, കോളേജ്, കോർപ്പറേറ്റ്, പ്രൈവറ്റ്: തരം അനുസരിച്ച് നിബന്ധന മാറും. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Three incubators called. Before you choose, ask three things: what they actually give (space, lab, mentors, investor connects), whether they take equity, and whether they know your sector. Government, academic, corporate and private incubators come with different terms. Save this.",
 cap_mg='Incubator theranjedukkum mumpu 3 chodyam: enthu tharum, equity chodikkunnundo, ningalude mekhalayil parichayamundo. Sarkkaar, college, corporate, private: tharam anusarichu nibandhana maarum. Ithu save cheyyu.')

duo('ibt005', 'lab_hardware', 'B', 'pharmacy', 'ബയോടെക് ആശയം.\nലാബ് ഇല്ല.\nഎവിടെ തുടങ്ങും?', [('V', 'wide', 'സിനീ, ആയുർവേദ ചേരുവയിൽ നിന്ന് ഒരു ബയോടെക് ആശയം ഉണ്ട്. പക്ഷേ ലാബ് ഇല്ല.'), ('A', 'A', 'പ്രവീണേ, ബയോടെക് സ്റ്റാർട്ടപ്പുകൾക്ക് ബൈറാക്കിന്റെ ബയോനെസ്റ്റ് ഇൻകുബേറ്ററുകൾ ഉണ്ട്.'), ('V', 'V', 'അവിടെ ലാബ് കിട്ടുമോ?'), ('A', 'A', 'ലാബ് സൗകര്യവും മെന്ററിംഗും ആണ് അവയുടെ ലക്ഷ്യം. ചില ഗ്രാന്റുകൾ പാർട്ണർ ഇൻകുബേറ്റർ വഴിയും.'), ('V', 'wide', 'സെലക്ഷൻ ഉറപ്പില്ല, പക്ഷേ ശരിയായ വാതിൽ ഇതാണ്.')],
 'ശരിയായ ലാബിലേക്ക്\nശരിയായ വാതിൽ', CTA_INCUBATION, theme='tip',
 cap_ml='ബയോടെക് ആശയമുണ്ട്, ലാബ് ഇല്ലേ? ബൈറാക്കിന്റെ ബയോനെസ്റ്റ് ഇൻകുബേറ്ററുകൾ ബയോടെക് സ്റ്റാർട്ടപ്പുകൾക്കുള്ളതാണ്. ചില ഗ്രാന്റുകൾ പാർട്ണർ ഇൻകുബേറ്റർ വഴി. സെലക്ഷൻ ഉറപ്പില്ല. ബയോടെക് സുഹൃത്തിന് അയക്കൂ.',
 cap_en="A biotech idea and no lab? BIRAC BioNEST incubators are built for biotech startups, and some grants such as BIRAC BIG come through partner incubators. Selection isn't guaranteed, but this is the right door. Send this to a biotech friend.",
 cap_mg='Biotech aashayamundu, lab ille? BIRAC-inte BioNEST incubator-ukal biotech startup-ukalkkullathaanu. Chila grant-ukal partner incubator vazhi. Selection urappilla. Biotech suhruthinu ayakku.')
