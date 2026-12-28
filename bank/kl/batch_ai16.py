# kl: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd081', 'new_shop', 'A', 'office', 'കട തുടങ്ങി 50 ദിവസം ചെലുതി. പേപ്പർ\nറെഡിയാണോ?', [('A', 'wide', 'രാഹുലേ, കട തുടങ്ങി 50 ദിവസം ചെലുതി. പേപ്പർ റെഡിയാണോ?'), ('V', 'V', 'നേഹ, പഞ്ചായത്ത് ലൈസൻസ് കിട്ടി. അടുത്ത ചോദ്യം എന്താണെന്ന് അറിയാമോ?'), ('A', 'A', 'ഷോപ്സ് ആക്ട് ഓൺലൈൻ ഫോം പൂരിപ്പിക്കണം. അതിനായി ലൈസൻസ് കോപ്പി വേണം.'), ('V', 'wide', '60 ദിവസത്തിനുള്ളിൽ ഫയൽ ചെയ്താൽ മാത്രം സുരക്ഷിതം.')],
 'സമയം ചെലുതിയാൽ\nഅപേക്ഷ ചെയ്യൂ.', topics.CTAS['kl'][0], theme='crm',
 cap_ml='പുതിയ കട തുടങ്ങിയറുപത് ദിവസം കഴിഞ്ഞോ? പഞ്ചായത്ത് ലൈസൻസ് കിട്ടിയ ശേഷം കേരള ഷോപ്സ് ആക്റ്റ് റജിസ്ട്രേഷൻ ഓൺലൈൻ ചെയ്യണം. ലൈസൻസ് കോപ്പി അറ്റാച് ചെയ്ത് 60 ദിവസത്തിനുള്ളിൽ സമർപ്പിക്കണം.\nനിങ്ങളുടെ ചെക്ക്ലിസ്റ്റിൽ ഇത് ഉണ്ടോ?',
 cap_en='Is it 60 days since you started your new shop? After getting the local body licence, you must register under the Kerala Shops and Commercial Establishments Act online. Attach the licence copy and submit within 60 days.\nIs this in your checklist?',
 cap_mg='Pothiya kada thudangi 60 dinam kadhino? Panchayat license kittiyonnu. Athinte neram Kerala Shops Act online register cheyyanam. License copy attach cheythu 60 dinathil film cheyyanam.\nNingalude checklist-il irunna?')

duo('lcd082', 'no_staff_shop', 'A', 'rooftop', 'സ്റ്റാഫ് ഒരാളും ഇല്ല. ഷോപ്സ് ആക്ട്\nവേണ്ടേ? പലരും തെറ്റു ചെയ്യുന്നു.', [('A', 'wide', 'ശ്യാമേ, എന്റെ കടയിൽ ജോലിക്കാർ ഒരാളും ഇല്ല. ഷോപ്സ് ആക്ട് വേണ്ടേ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, സ്റ്റാഫ് ഇല്ലാത്തോളം വേണ്ടെന്ന് കരുതിയാൽ മതിയോ?'), ('A', 'A', 'ഏത് കടത്തിനും, സ്റ്റാഫ് ഇല്ലാതിരിക്കുമ്പോലും, ഷോപ്സ് ആക്ട് റജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('V', 'wide', 'സ്റ്റാഫ് എണ്ണം കണക്കാക്കേണ്ട. കട ഇരിക്കുന്നുണ്ടെങ്കിൽ ഫയൽ ചെയ്യണം.')],
 'സ്റ്റാഫ് ഇല്ലെങ്കിലും\nറജിസ്ട്രേഷൻ വേണം.', topics.CTAS['kl'][0], theme='new',
 cap_ml='ശബ്ദം കേട്ടവർക്ക് മാത്രം മതിയെന്ന് കരുതരുത്. സ്റ്റാഫ് ഇല്ലാത്ത വ്യക്തിഗത കടങ്ങളിൽ പോലും ഷോപ്സ് ആക്ട് റജിസ്ട്രേഷൻ നിർബന്ധമാണ്. ലോക്കൽ ബോഡി ലൈസൻസിനൊപ്പം ഇത് ഓൺലൈൻ ചെയ്യണം.\nനിങ്ങളുടെ കടയിൽ ഇത് ചെയ്തു തീർന്നോ?',
 cap_en="Don't assume you are safe if there is no staff. Shops Act registration is mandatory even for individual shops with no employees. You must do this online along with the local body licence.\nHave you completed this for your shop?",
 cap_mg='Staff illathinte shop-ilum Shops Act registration mandatory. Local body license onnum onnum online cheyyanam. Personal shop-ilum ede chathal illa.\nNingalude shop-il idu complete cheythatha?')

duo('lcd083', 'town_business', 'A', 'beach', 'ഗൾഫിൽ നിന്ന് മടങ്ങി കട തുടങ്ങി.\nനാട്ടിലേക്കുള്ള പേപ്പർ റെഡിയോ?', [('A', 'wide', 'നിഖിലേ, ഗൾഫിൽ നിന്ന് മടങ്ങി കട തുടങ്ങി. നാട്ടിലേക്കുള്ള പേപ്പർ റെഡിയോ?'), ('V', 'V', 'ദിവ്യേ, അവിടെയുള്ള ലൈസൻസ് ഇവിടെയും പ്രവർത്തിക്കുമെന്ന് കരുതി.'), ('A', 'A', 'ഓരോ സ്ഥലത്തും അതിന്റെ ലൈസൻസ്. ഇവിടെ പഞ്ചായത്ത് ലൈസൻസ്, ഷോപ്സ് ആക്ട് വേണം.'), ('V', 'wide', 'ഇവിടെയുള്ള നിയമം പാലിക്കേണ്ടത് നിങ്ങൾ. പുതിയ ഓൺലൈൻ ഫോം ചെയ്യണം.')],
 'നാട്ടിലേക്ക് വന്നാൽ\nപേപ്പർ പുതുക്കണം.', topics.CTAS['kl'][1], theme='faq',
 cap_ml='ഗൾഫിൽ നിന്ന് മടങ്ങി കേരളത്തിൽ കട തുടങ്ങുന്നവർ ശ്രദ്ധിക്കുക. അവിടെയുള്ള ലൈസൻസ് ഇവിടെ പ്രവർത്തിക്കില്ല. ഇവിടെ പഞ്ചായത്ത് ലൈസൻസ്, ഷോപ്സ് ആക്ട് റജിസ്ട്രേഷൻ വേണം.\nനിങ്ങളുടെ സുഹൃത്തിന് ഇത് പറയാൻ സമയമാണോ?',
 cap_en='Gulf returnees starting a shop in Kerala, please note. Your Gulf licence will not work here. You need a local body licence and Shops Act registration in Kerala.\nIs it time to tell your friend about this?',
 cap_mg='Gulf-il ninna madhamgi Kerala-il kada thudangunavar shradhikkuka. Avide irunna license ivide work aakanilla. Ivude Panchayat license, Shops Act registration vechu.\nNingalude friend-kku idu parayanu samayam ayirunna?')

duo('lcd084', 'new_shop', 'B', 'gym', 'പഞ്ചായത്ത് ലൈസൻസ് കിട്ടി. ഷോപ്സ്\nആക്ട് എപ്പോഴാണ്?', [('A', 'wide', 'ജസ്റ്റിനേ, പഞ്ചായത്ത് ലൈസൻസ് കിട്ടി. ഷോപ്സ് ആക്ട് എപ്പോഴാണ്?'), ('V', 'V', 'റിയാ, ഒരേ സമയം അങ്ങനെ ചെയ്യില്ലേ?'), ('A', 'A', 'ആദ്യം ലൈസൻസ്, ശേഷം ഷോപ്സ് ആക്ട്. കോപ്പി അറ്റാച്ച് ചെയ്യണം.'), ('V', 'wide', 'ക്രമം തെറ്റിയാൽ ഫയൽ തിരിച്ചു വരും. സമയം നഷ്ടപ്പെടും.')],
 'ലൈസൻസ് ആദ്യം\nപേപ്പർ ശേഷം.', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കടയുടമകൾ മറക്കുന്ന ഒരു ക്രമം. ആദ്യം ലോക്കൽ ബോഡി ലൈസൻസ്, അതുപൊരുത്തി ഷോപ്സ് ആക്ട് റജിസ്ട്രേഷൻ ഓൺലൈൻ ചെയ്യണം. കോപ്പി അറ്റാച്ച് ചെയ്താൽ മാത്രം ഫയൽ അംഗീകരിക്കും.\nനിങ്ങളുടെ കടയിൽ ഇത് ശരിയായ ക്രമത്തിലാണോ?',
 cap_en='A step shop owners often forget. First local body licence, then online Shops Act registration. The file will only be accepted if the licence copy is attached.\nIs your shop following this correct order?',
 cap_mg='Kada udamal marakkunna oru kramam. Athinte local body license, athu poruthu Shops Act online registration. Copy attach cheythamma file accept aakan.\nNingalude shop-il idu correct order-il aayirunna?')

duo('lct085', 'new_shop', 'A', 'rooftop', '3 കാര്യം: കട തുടങ്ങും മുമ്പ് ഇത്\nചെയ്തു കഴിയില്ല', [('A', 'wide', 'ശ്യാമേ, കട തുടങ്ങും മുമ്പ് ഇത് ചെയ്തു കഴിയില്ല'), ('V', 'V', 'ആര്യേ, എന്തുകൊണ്ടാണത്? എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', '1. ലൈസൻസ് വേണം. 2. ഷോപ്സ് ആക്ട് വേണം. 3. 60 ദിവസം കഴിയാൻ പാടില്ല.'), ('V', 'wide', 'ആദ്യം പേപ്പർ, പിന്നെ ലോക്കൽ ബോഡി അംഗീകാരം. ക്രമം പാലിക്കൂ.')],
 'പേപ്പർ വെറുതേ\nസമയം നഷ്ടപ്പെടും.', topics.CTAS['kl'][0], theme='tip',
 cap_ml='പുതിയ കട തുടങ്ങുന്നവർക്ക് 3 കാര്യം. ലൈസൻസ്, ഷോപ്സ് ആക്ട്, 60 ദിവസ പരിധി. ഇവ ചെയ്യാതെ കട തുടങ്ങരുത്. സമയം നഷ്ടപ്പെടും, പിന്നെ തിരുത്താനും സമയം വേണ്ടിവരും.\nനിങ്ങളുടെ സുഹൃത്തിന് ഇത് അറിയിച്ചോ?',
 cap_en='3 things for new shop owners. Licence, Shops Act, and the 60-day limit. Do not start a shop without these. It will waste time and you will have to fix it later.\nDid you tell your friend about this?',
 cap_mg='Pothiya kada thudangunavarkku 3 kayam. License, Shops Act, 60 dinam paridhi. Iva cheyyatha kada thudangal. Samayam nashtathu, pinnu thiruttanu samayam vechuvrum.\nNingalude friend-kku idu arithikkuna?')

