# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd324', 'career_switch', 'A', 'office', 'ജോലി വിട്ട് ബിസിനസ് തുടങ്ങാൻ വരട്ടെ', [('A', 'wide', 'രാഹുലേ, ഐഡിയ വന്നു ഉടൻ ജോലി ഉപേക്ഷിക്കേണ്ട.'), ('V', 'V', 'നേഹ, പിന്നെ എങ്ങനെയാണ് ടെസ്റ്റ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ആദ്യം സൈഡ് പ്രൊജക്റ്റ് ആയി ചെയ്തു നോക്കൂ.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ വന്നാൽ മാത്രം മാറുക.')],
 'ജോലി കളയരുത്\nസൈഡ് പ്രൊജക്റ്റ് നോക്കൂ', topics.CTAS['idea'][0], theme='crm',
 cap_ml='ജോലി വിട്ട് പെട്ടെന്ന് ബിസിനസ് തുടങ്ങാൻ ഇറങ്ങരുത്. ആദ്യം സൈഡ് പ്രൊജക്റ്റ് ആയി ടെസ്റ്റ് ചെയ്യൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Do not quit your job immediately to start a business. Test it as a side project first. What are your thoughts on this?',
 cap_mg='Joli vittu pettannu business thudangan irangaruthu. Aadhyam side project aayi test cheyyoo. Ningalkku ithil enthu samshayamanu?')

duo('ivd326', 'side_project', 'B', 'rooftop', 'യഥാർത്ഥ ഓർഡറുകൾ ആണ് പ്രധാനം', [('A', 'wide', 'ശ്യാമേ, സോഷ്യൽ മീഡിയയിൽ ലൈക്കുകൾ മാത്രം പോരാ.'), ('V', 'V', 'ആര്യേ, പിന്നെ എന്താണ് നോക്കേണ്ടത്?'), ('A', 'A', 'യഥാർത്ഥ കസ്റ്റമർ ഓർഡറുകൾ ലഭിക്കുന്നുണ്ടോ എന്ന് നോക്കൂ.'), ('V', 'wide', 'ഓർഡറുകൾ ഉണ്ടെങ്കിൽ മാത്രം മുന്നോട്ട് പോവുക.')],
 'ലൈക്കുകൾ അല്ല\nയഥാർത്ഥ ഓർഡർ', topics.CTAS['idea'][0], theme='new',
 cap_ml='സോഷ്യൽ മീഡിയയിലെ ലൈക്കുകൾ മാത്രം കണ്ട് ബിസിനസ് വിജയിക്കുമെന്ന് കരുതരുത്. യഥാർത്ഥ ഓർഡറുകൾ വരുന്നുണ്ടോ എന്ന് നോക്കൂ. VALIDATE എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Do not assume a business will succeed just based on social media likes. Check if real orders are coming. Comment VALIDATE',
 cap_mg='Social media-യിലെ likes mathram kandu business vijayikkumennu karutharuthu. Yathartha order-ukal varunnundo ennu nokkoo. Comment VALIDATE')

duo('ivd327', 'build_first', 'A', 'metro', 'ഒന്നിൽ മാത്രം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'കിരണേ, പല നിഷുകൾ ഒന്നിച്ച് തുടങ്ങിയാൽ എന്താകും?'), ('V', 'V', 'അഞ്ജലീ, ശ്രദ്ധ മുഴുവൻ നഷ്ടപ്പെടില്ലേ?'), ('A', 'A', 'ആദ്യം ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുത്ത് ടെസ്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'അത് വിജയിച്ചാൽ മാത്രം അടുത്തതിലേക്ക് പോവുക.')],
 'ഒരു നിഷ്\nആദ്യം വിജയിപ്പിക്കൂ', topics.CTAS['idea'][0], theme='crm',
 cap_ml='ഒന്നിലധികം നിഷുകൾ ഒരേസമയം ചെയ്യാൻ നോക്കിയാൽ ബുദ്ധിമുട്ടാകും. ആദ്യം ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുത്ത് ടെസ്റ്റ് ചെയ്യൂ. VALIDATE എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Trying to do multiple niches at once will be difficult. Choose one niche first and test it. Comment VALIDATE',
 cap_mg='Oonniladhika nish-ukal oresamayam cheyyan nokkiyal buddimuttakum. Aadhyam oru nish mathram theranjeduthu test cheyyoo. Comment VALIDATE')

duo('ivd328', 'occasion_products', 'A', 'home', 'ഗിഫ്റ്റ് ബിസിനസിൽ ഇത് നോക്കണം', [('A', 'wide', 'അരുണേ, ഗിഫ്റ്റ് അല്ലെങ്കിൽ കസ്റ്റം വർക്ക് തുടങ്ങുന്നുവോ?'), ('V', 'V', 'സ്നേഹേ, എന്താണ് ആദ്യം പരിശോധിക്കേണ്ടത്?'), ('A', 'A', 'റിപ്പീറ്റ് ഓർഡർ തരുന്ന കസ്റ്റമർമാർ ഉണ്ടോ എന്ന് നോക്കൂ.'), ('V', 'wide', 'റിപ്പീറ്റ് കസ്റ്റമർ ഇല്ലെങ്കിൽ നിലനിൽപ്പ് പ്രയാസമാണ്.')],
 'റിപ്പീറ്റ് ഓർഡർ\nവളരെ പ്രധാനം', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസോ കസ്റ്റം വർക്കോ തുടങ്ങുമ്പോൾ റിപ്പീറ്റ് ഓർഡർ തരുന്ന കസ്റ്റമർമാർ ഉണ്ടോ എന്ന് പരിശോധിക്കണം. IDEA എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='When starting a gift business or custom work, check if there are customers giving repeat orders. Comment IDEA',
 cap_mg='Gift business-o custom work-o thudangumbol repeat order tharunna customer-kal undundo ennu parisodhikkanam. Comment IDEA')

duo('ivt329', 'career_switch', 'A', 'gym', '3 കാര്യം: ബിസിനസ് ഐഡിയ വാലിഡേഷൻ', [('A', 'wide', 'ജസ്റ്റിനേ, ഐഡിയ വാലിഡേഷൻ ചെയ്യുമ്പോൾ മൂന്ന് കാര്യം ഓർക്കുക.'), ('V', 'V', 'റിയാ, എന്തൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'ഒന്ന് നിഷ് തിരഞ്ഞെടുക്കുക, രണ്ട് സോഷ്യൽ മീഡിയയിൽ ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യുക.'), ('V', 'wide', 'മൂന്ന് കൈകൊണ്ട് ആദ്യ ഓർഡറുകൾ നടത്തി നോക്കുക.')],
 'മൂന്ന് കാര്യം\nതീർച്ചയായും ചെയ്യുക', topics.CTAS['idea'][0], theme='tip',
 cap_ml='ബിസിനസ് ഐഡിയ വാലിഡേഷൻ ചെയ്യുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക. ഐഡിയ വിജയിക്കാൻ ഇത് സഹായിക്കും. VALIDATE എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='Remember these three things when doing business idea validation. Comment VALIDATE',
 cap_mg='Business idea validation cheyumbol ee moonu karyangal orkkuka. Idea vijayikkan ithu sahayikkum. Comment VALIDATE')
