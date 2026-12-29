# fssai: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd246', 'packaged_food', 'B', 'office', 'പാക്കറ്റിൽ ആരുടെ\nനമ്പർ അടിക്കണം?', [('A', 'wide', 'രാഹുലേ, മറ്റൊരു യൂണിറ്റിൽ ഉണ്ടാക്കുന്ന ചിപ്സ് എന്റെ ബ്രാൻഡിൽ വിൽക്കുമ്പോൾ ആരുടെ നമ്പർ വേണം?'), ('V', 'V', 'നേഹ, നിങ്ങളുടെ ബ്രാൻഡ് ഉടമയുടെ നമ്പറും ഉണ്ടാക്കുന്ന യൂണിറ്റിന്റെ നമ്പറും വേണം.'), ('A', 'A', 'രണ്ട് FSSAI നമ്പറുകളും പാക്കറ്റിൽ കാണിക്കണം എന്നാണോ?'), ('V', 'wide', 'അതെ, ലേബലിൽ ബ്രാൻഡ് ഓണറുടെയും മാനുഫാക്ചററുടെയും വിവരങ്ങൾ കൃത്യമായി വേണം.')],
 'ലേബലിൽ രണ്ട്\nനമ്പറും നിർബന്ധം', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='പാക്കേജ്ഡ് ഫുഡ് വിൽക്കുമ്പോൾ ലേബലിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ പലതുണ്ട്. ബ്രാൻഡ് ഉടമയുടെയും നിർമ്മാതാവിന്റെയും നമ്പർ അതിൽ ഉണ്ടോ? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="There are many things to note on the label when selling packaged food. Does it have the brand owner's and manufacturer's numbers? What doubt do you have? Comment below, we will make reels for good questions.",
 cap_mg='Packaged food vilkkumpol labelil shraddhikkenda karyangal palathundu. Brand ownerudeyum nirmmathavinum number athil undo? Ningalkku ithil enthu samshayam aanu? Comment cheyyu, nalla chodyangalkku njangal reel cheyyum.')

duo('fsd247', 'cloud_kitchen', 'B', 'metro', 'ഓൺലൈൻ വിൽപനയ്ക്ക്\nവേറെ ലൈസൻസ്?', [('A', 'wide', 'കിരണേ, സ്വന്തം വെബ്സൈറ്റ് വഴി ബിരിയാണി വിൽക്കാൻ സാധാരണ FSSAI മതിയോ?'), ('V', 'V', 'അഞ്ജലീ, പോരാ, ഇ-കൊമേഴ്സ് കാറ്റഗറി കൂടി നിങ്ങളുടെ ലൈസൻസിൽ ചേർക്കണം.'), ('A', 'A', 'ഡെലിവറി ആപ്പുകളിൽ മാത്രം വിൽക്കുന്നവർക്കും ഇത് വേണോ?'), ('V', 'wide', 'അവർക്കും വേണം, ഓരോ ലൊക്കേഷനിലെ യൂണിറ്റിനും കൃത്യമായ രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.')],
 'ഓൺലൈൻ വിൽപനയ്ക്ക്\nഇ-കൊമേഴ്സ് കാറ്റഗറി', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഓൺലൈൻ വഴി ഭക്ഷണം വിൽക്കുന്നവർക്ക് ഇ-കൊമേഴ്സ് കാറ്റഗറി ലൈസൻസ് ആവശ്യമാണ്. നിങ്ങളുടെ ബിസിനസ് ഓൺലൈനിൽ ഉണ്ടോ? കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='E-commerce category licence is required for those selling food online. Is your business online? Comment to know more.',
 cap_mg='Online vazhi bhakshanam vilkkunnavarkku e-commerce category licence aavashyam aanu. Ningalude business onlinil undo? Kooduthal ariyan comment cheyyu.')

duo('fsd248', 'spice_exporter', 'B', 'beach', 'മെയ് 31 കഴിഞ്ഞ്\nറിട്ടേൺ നൽകിയാൽ?', [('A', 'wide', 'നിഖിലേ, സ്പൈസ് എക്സ്പോർട്ട് ചെയ്യുന്നവർ ഫോം D-1 റിട്ടേൺ എന്നാണ് നൽകേണ്ടത്?'), ('V', 'V', 'ദിവ്യേ, എല്ലാ വർഷവും മെയ് 31-ന് മുമ്പ് FoSCoS പോർട്ടൽ വഴി ഫയൽ ചെയ്യണം.'), ('A', 'A', 'വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('V', 'wide', 'ജൂൺ ഒന്ന് മുതൽ ദിവസം നൂറ് രൂപ വെച്ച് ലേറ്റ് ഫീ വരും, അത് ഒഴിവാക്കാൻ ശ്രദ്ധിക്കൂ.')],
 'മെയ് 31-ന് മുമ്പ്\nവാർഷിക റിട്ടേൺ', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ലൈസൻസ് ഉള്ള മാനുഫാക്ചറേഴ്സും ഇംപോർട്ടേഴ്സും മെയ് 31-ന് മുമ്പ് വാർഷിക റിട്ടേൺ നൽകണം. നിങ്ങൾ ഇത് കൃത്യമായി ചെയ്യാറുണ്ടോ?',
 cap_en='Licensed manufacturers and importers must file annual returns before May 31. Do you file it regularly?',
 cap_mg='Licence ulla manufacturersum importersum May 31-nu munpu varshika return nalkanam. Ningal ithu krithyamayi cheyyarundo?')

duo('fst249', 'cafe_owner', 'B', 'classroom', '3 കാര്യം:\nനിങ്ങളുടെ ലേബലിൽ', [('A', 'wide', 'ആദർശേ, ഭക്ഷണ പാക്കറ്റിലെ ലേബലിൽ നിർബന്ധമായും ഉണ്ടായിരിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'നിമ്മീ, ഒന്ന്, വെജ് അല്ലെങ്കിൽ നോൺ-വെജ് ചിഹ്നം മുൻവശത്ത് തന്നെ വേണം.'), ('A', 'A', 'മറ്റുള്ളവ ഏതൊക്കെയാണ്?'), ('V', 'wide', 'അലർജി ഉണ്ടാക്കുന്ന സാധനങ്ങൾ ഉണ്ടെങ്കിൽ അത് പ്രത്യേകം പറയണം, ഒപ്പം എക്സ്പയറി ഡേറ്റും.')],
 'ലേബലിൽ കൃത്യമായ\nവിവരങ്ങൾ നൽകൂ', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ഭക്ഷണ പാക്കറ്റുകൾ ലേബൽ ചെയ്യുമ്പോൾ ഈ കാര്യങ്ങൾ വിട്ടുപോകരുത്. നിങ്ങളുടെ ലേബലിൽ ഇവയെല്ലാം ഉണ്ടോ? സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="Don't miss these things when labelling food packets. Are all these on your label? Comment your doubts.",
 cap_mg='Bhakshana packetukal label cheyyumpol ee karyangal vittupokaruthu. Ningalude labelil ivayellam undo? Samshyangal comment cheyyu.')

duo('fsd250', 'home_baker', 'B', 'library', 'നമ്പർ ഇല്ലാതെ\nവിൽക്കാൻ പറ്റുമോ?', [('A', 'wide', 'അനൂപേ, വീട്ടിൽ ഉണ്ടാക്കുന്ന കേക്ക് ചെറിയ കടകളിൽ കൊടുക്കാൻ FSSAI നിർബന്ധമാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അതെ, 14 അക്കമുള്ള നമ്പർ ഇല്ലാതെ ഭക്ഷണം വിൽക്കുന്നത് നിയമവിരുദ്ധമാണ്.'), ('A', 'A', 'പിടിക്കപ്പെട്ടാൽ വലിയ തുക പിഴ വരുമെന്ന് കേട്ടിട്ടുണ്ട്, സത്യമാണോ?'), ('V', 'wide', 'അഞ്ച് ലക്ഷം വരെ പിഴയും ആറ് മാസം വരെ തടവും ലഭിക്കാവുന്ന കുറ്റമാണിത്.')],
 'FSSAI നമ്പർ\nഇല്ലാതെ വിൽക്കരുത്', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ഒരു ചെറിയ ബിസിനസ് ആണെങ്കിൽ പോലും FSSAI നമ്പർ ഇല്ലാതെ ഭക്ഷണം വിൽക്കരുത്. പുതിയതായി കട തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even for a small business, do not sell food without an FSSAI number. Send this to your friend who is starting a new shop.',
 cap_mg='Oru cheriya business aanengil polum FSSAI number illathe bhakshanam vilkkaruthu. Puthiyathayi kada thudangunna ningalude koottukaranu ithu ayachu kodukkoo.')

