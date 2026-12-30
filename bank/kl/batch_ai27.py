# kl: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd140', 'no_staff_shop', 'B', 'office', 'സ്റ്റാഫില്ലാത്ത കടയ്ക്ക് ഷോപ്സ്\nആക്ട് വേണമെന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫില്ലാത്ത കടയ്ക്ക് ഷോപ്സ് ആക്ട് വേണമെന്നുണ്ടോ?'), ('V', 'V', 'നേഹ, ഒരാളും ജോലിക്ക് ഇല്ലല്ലോ, എന്തിനാ ആക്ട്?'), ('A', 'A', 'ആളുകൾ ഇല്ലെങ്കിലും കട തുടങ്ങിയാൽ ഷോപ്സ് ആക്ട് വേണം.'), ('V', 'wide', 'ജീവനക്കാർ ഇല്ലെങ്കിലും ഓൺലൈനായി രജിസ്റ്റർ ചെയ്യണം.')],
 'കട തുടങ്ങിയാൽ\nഷോപ്സ് ആക്ട് വേണം', topics.CTAS['kl'][0], theme='crm',
 cap_ml='ജീവനക്കാർ ഇല്ലെങ്കിലും കട തുടങ്ങിയാൽ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുത്തിരിക്കണം. കട തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈനായി അപേക്ഷിക്കണം. നിങ്ങളുടെ കടയിൽ ഈ ലൈസൻസ് ഉണ്ടോ?',
 cap_en='Even if you have no employees, registering under the Shops and Commercial Establishments Act is compulsory in Kerala. You must apply online within 60 days of starting. Is your shop registered?',
 cap_mg='Staff illenkilum kada thudangiyal Shops Act registration eduthirikkanam. Kada thudangi 60 divasathinakam online aayi apeshikkanam. Ningalude kadayil ee licence undo?')

duo('lcd141', 'new_shop', 'A', 'metro', 'GST ഉണ്ടെങ്കിൽ പഞ്ചായത്ത് ലൈസൻസ്\nഒഴിവാക്കാമോ?', [('A', 'wide', 'കിരണേ, GST ഉണ്ടെങ്കിൽ പഞ്ചായത്ത് ലൈസൻസ് ഒഴിവാക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, GST എടുത്താൽ പിന്നെ വേറെ പേപ്പർ വേണ്ടെന്നല്ലേ?'), ('A', 'A', 'അതല്ല കാര്യം, GST തദ്ദേശ ലൈസൻസിന് പകരമാവില്ല.'), ('V', 'wide', 'പ്രാദേശിക ലൈസൻസ് വേറെ തന്നെ എടുക്കണം.')],
 'GST മാത്രം പോരാ\nതദ്ദേശ ലൈസൻസ് വേണം', topics.CTAS['kl'][0], theme='faq',
 cap_ml='GST അല്ലെങ്കിൽ FSSAI ഉള്ളതുകൊണ്ട് മാത്രം പ്രാദേശിക തദ്ദേശ സ്വയംഭരണ ലൈസൻസ് ഒഴിവാകില്ല. ഓരോ സ്ഥാപനത്തിനും തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ് നിർബന്ധമാണ്. നിങ്ങളുടെ കടയ്ക്ക് ഈ ലൈസൻസ് ഉണ്ടോ?',
 cap_en='Having a GST or FSSAI registration does not replace your local-body licence. Every business needs its local-body clearance separately. Have you obtained yours?',
 cap_mg='GST allenkil FSSAI ullathukond maathram praadeshika local body licence ozhivaakilla. Ooro sthaapanathinum local body licence nirbandhamaanu. Ningalude kadaykku ee licence undo?')

duo('lcd142', 'town_business', 'B', 'rooftop', 'നഗരത്തിലെ ലൈസൻസിന് എവിടെ\nഅപേക്ഷിക്കണം?', [('A', 'wide', 'ശ്യാമേ, നഗരത്തിലെ ലൈസൻസിന് എവിടെ അപേക്ഷിക്കണം?'), ('V', 'V', 'ആര്യേ, മുൻസിപ്പാലിറ്റി ഓഫീസിൽ നേരിട്ട് പോയാൽ പോരെ?'), ('A', 'A', 'ഇപ്പോൾ കെസ്മാർട്ട് പോർട്ടൽ വഴി ഓൺലൈനായി ചെയ്യണം.'), ('V', 'wide', 'തദ്ദേശ ലൈസൻസ് കഴിഞ്ഞേ ഷോപ്സ് ആക്ട് ലഭിക്കൂ.')],
 'നഗര ലൈസൻസിന്\nകെസ്മാർട്ട് വഴി അപേക്ഷിക്കാം', topics.CTAS['kl'][1], theme='new',
 cap_ml='കേരളത്തിലെ നഗരസഭകളിലും കോർപ്പറേഷനുകളിലും പുതിയ ലൈസൻസിന് കെസ്മാർട്ട് പോർട്ടൽ വഴിയാണ് അപേക്ഷിക്കേണ്ടത്. ഈ ലൈസൻസ് ലഭിച്ച ശേഷമാണ് ഷോപ്സ് ആക്ടിന് അപേക്ഷിക്കേണ്ടത്. പോർട്ടലിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='In Kerala municipalities and corporations, trade licences are issued through the K-SMART portal. Get your local licence first before applying for Shops Act. Need details on K-SMART?',
 cap_mg='Keralathile nagarasabhakalilum corporationsilum puthiya licencin K-SMART portal vazhiyaanu apeshikkendath. Ee licence labhicha sheshamannu Shops Actil apeshikkendath. K-SMARTine kurich kooduthal ariyo?')

duo('lcd144', 'home_office', 'B', 'home', 'ഓഫീസ് മുറി മാത്രം മതിയാകുമോ ലൈസൻസ്\nഎടുക്കാൻ?', [('A', 'wide', 'അരുണേ, ഓഫീസ് മുറി മാത്രം മതിയാകുമോ ലൈസൻസ് എടുക്കാൻ?'), ('V', 'V', 'സ്നേഹേ, സാധനങ്ങൾ വിൽക്കുന്നില്ലെങ്കിൽ ലൈസൻസ് വേണമെന്നുണ്ടോ?'), ('A', 'A', 'കച്ചവടം ഇല്ലെങ്കിലും ഓഫീസ് സ്ഥാപിച്ചാൽ ഷോപ്സ് ആക്ട് വേണം.'), ('V', 'wide', 'തുടങ്ങി അറുപത് ദിവസത്തിനകം അപേക്ഷ സമർപ്പിക്കണം.')],
 'ഓഫീസുകൾക്കും നിർബന്ധമായും\nലൈസൻസ് വേണം', topics.CTAS['kl'][0], theme='crm',
 cap_ml='സാധനങ്ങൾ നേരിട്ട് വിൽക്കുന്നില്ലെങ്കിലും ഒരു വാണിജ്യ ഓഫീസ് തുറന്നാൽ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. പ്രവർത്തനം തുടങ്ങി അറുപത് ദിവസത്തിനകം ഓൺലൈൻ വഴി അപേക്ഷിക്കണം. ഇതിൽ എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Even if you do not sell physical goods, opening a commercial office requires registration under the Shops and Commercial Establishments Act within 60 days. Any questions on this?',
 cap_mg='Saadhanangal nerittu vilkkunnathellenkilum oru commercial office thurannal Shops Act registration nirbandhamaanu. Pravarthanam thudangi 60 divasathinakam online vazhi apeshikkanam. Ithil enthenkilum samshayamundo?')

duo('lcd145', 'new_shop', 'B', 'library', 'ഷോപ്സ് ആക്ട് പുതുക്കാൻ മറന്നാൽ എന്ത്\nചെയ്യും?', [('A', 'wide', 'അനൂപേ, ഷോപ്സ് ആക്ട് പുതുക്കാൻ മറന്നാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഗ്രീഷ്മേ, കാലാവധി കഴിയുന്ന അന്ന് അപേക്ഷിച്ചാൽ പോരെ?'), ('A', 'A', 'അതല്ല, കാലാവധിക്ക് മുപ്പത് ദിവസം മുമ്പ് അപേക്ഷിക്കണം.'), ('V', 'wide', 'LCAS പോർട്ടൽ വഴി ഓൺലൈനായി പുതുക്കാം.')],
 'കട തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി തീരുന്നതിന് കുറഞ്ഞത് മുപ്പത് ദിവസം മുമ്പെങ്കിലും LCAS പോർട്ടൽ വഴി പുതുക്കാൻ അപേക്ഷിക്കണം. കൃത്യസമയത്ത് അപേക്ഷിച്ചാൽ ഓട്ടോമാറ്റിക്കായി പുതുക്കി ലഭിക്കും. പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='You must apply for Shops Act renewal on the LCAS portal at least 30 days before the certificate expires. Timely applications are renewed automatically. Send this to a friend starting a shop.',
 cap_mg='Shops Act certificate kaalaavadhi theerunnathinu kuranjath 30 divasam mumbenkilum LCAS portal vazhi puthukkaan apeshikkanam. Krithyasamayath apeshichaal automatically puthukki labhikkum. Puthiya kada thudangunna koottukaaranu ith ayachu kodukkoo.')

duo('lct146', 'new_shop', 'A', 'beach', '3 കാര്യം: കേരളത്തിൽ ലൈസൻസ്\nഎടുക്കുമ്പോൾ', [('A', 'wide', 'നിഖിലേ, 3 കാര്യം: കേരളത്തിൽ ലൈസൻസ് എടുക്കുമ്പോൾ'), ('V', 'V', 'ദിവ്യേ, ഏതാണ് ആദ്യത്തെ സ്റ്റെപ്പ്?'), ('A', 'A', 'ആദ്യം തദ്ദേശ ലൈസൻസ് എടുക്കണം, പിന്നെ ഷോപ്സ് ആക്ട്.'), ('V', 'wide', 'കട തുടങ്ങുന്നിടത്തെ തദ്ദേശ ബോർഡിലാണ് അപേക്ഷിക്കേണ്ടത്.')],
 'ആദ്യം തദ്ദേശ ലൈസൻസ്\nപിന്നെ ഷോപ്സ് ആക്ട്', topics.CTAS['kl'][0], theme='tip',
 cap_ml='കേരളത്തിൽ പുതിയ ബിസിനസ്സ് തുടങ്ങുമ്പോൾ ഓർക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. 1. ആദ്യം തദ്ദേശ സ്വയംഭരണ ലൈസൻസ് എടുക്കുക. 2. അതിന്റെ കോപ്പി വച്ച് 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ടിന് അപേക്ഷിക്കുക. 3. നിങ്ങൾ താമസിക്കുന്ന സ്ഥലത്തല്ല, കട നിൽക്കുന്ന തദ്ദേശ ബോർഡിലാണ് ലൈസൻസ് എടുക്കേണ്ടത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='3 things to remember for Kerala licences: 1. Get local-body licence first. 2. Apply for Shops Act within 60 days using local licence copy. 3. Apply where the shop is located, not where you live. What question do you have on this? Comment below, we will make reels for good questions.',
 cap_mg='Keralathil puthiya business thudangumpol oorkkenda 3 pradhaana kaaryangal. 1. Aadhyam local body licence edukuka. 2. Athinte copy vechu 60 divasathinakam Shops Actin apeshikkuka. 3. Ningal thaamasikkunna sthalathalla kada nilkkunna local bodyyilaanu licence edukkendath. Ningalkku ithil enth samshayamaanu? Comment cheyyu, nalla chodhyangalkk njangal reel cheyyum.')

