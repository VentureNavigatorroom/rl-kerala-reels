# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd149', 'esop_employee', 'B', 'library', 'വെസ്റ്റിംഗ് കാലാവധി എത്ര\nനാളായിരിക്കണം?', [('A', 'wide', 'അനൂപേ, ഓപ്ഷൻ കിട്ടിയ ഉടൻ ഷെയർ വാങ്ങാൻ പറ്റുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ഗ്രാന്റും വെസ്റ്റിംഗും തമ്മിൽ ഒരു വർഷമെങ്കിലും വേണം.'), ('A', 'A', 'ആ നിയമം പാലിച്ചാൽ മാത്രമെ അടുത്ത ഘട്ടത്തിലേക്ക് പോകൂ.'), ('V', 'wide', 'ബാക്കി സമയക്രമം കമ്പനിയുടെ സ്കീമിലുണ്ട്.')],
 'ഗ്രാന്റും വെസ്റ്റിംഗും തമ്മിൽ\nകുറഞ്ഞത് ഒരു വർഷം വേണം.', topics.CTAS['esop'][1], theme='new',
 cap_ml='ഗ്രാൻഡും വെസ്റ്റിംഗും തമ്മിൽ എത്ര കാലയളവ് വേണം? ഒരു വർഷമെങ്കിലും കാത്തിരിക്കേണ്ട നിയമം അറിയാമോ?',
 cap_en='How long between grant and vesting? At least one year is required.',
 cap_mg='Grantum vestingum thammil ethra kalalavu venam? Oru varshamengilum kathirikkanam.')

duo('est152', 'first_hires', 'B', 'metro', '3 കാര്യം: എഴുതി തയ്യാറാക്കേണ്ടത്.', [('A', 'wide', 'കിരണേ, വാട്സ്ആപ്പിൽ ഓഫർ കൊടുത്താൽ നിയമപരമാകുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, സ്കീമും എഴുതിയ ഗ്രാന്റും വേണം.'), ('A', 'A', 'ബോർഡ് തീരുമാനിച്ചാൽ മാത്രം പോരാ.'), ('V', 'wide', 'സ്പെഷ്യൽ റെസല്യൂഷൻ കൂടി പാസാക്കണം.')],
 'വാട്സ്ആപ്പ് വാക്ക് പോരാ,\nസ്കീമും ഗ്രാന്റും വേണം.', topics.CTAS['esop'][0], theme='tip',
 cap_ml='വാട്സ്ആപ്പിൽ ഓഫർ കൊടുത്താൽ മതിയോ? മൂന്ന് പ്രധാന കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുക.',
 cap_en='Three things to remember: a WhatsApp promise is not enough, you need a proper scheme.',
 cap_mg='WhatsApp offer mathiyo? Moonnu karyangal arinjirikkanam.')

duo('esd153', 'esop_employee', 'B', 'hospital', 'ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ നികുതി!', [('A', 'wide', 'ജോസഫേ, ഓപ്ഷൻ വാങ്ങി ഷെയർ എടുത്തു.'), ('V', 'V', 'ലക്ഷ്മീ, ഇതിന് ഉടൻ നികുതി അടക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ന്യായവിലയും എക്സർസൈസ് വിലയും തമ്മിലുള്ള വ്യത്യാസം വരുമാനം.'), ('V', 'wide', 'ഐഎംബി സർട്ടിഫിക്കറ്റ് ഉണ്ടെങ്കിൽ നികുതി നീട്ടി വെക്കാം.')],
 'വ്യത്യാസം ശമ്പളമായി\nകണക്കാക്കും, സർട്ടിഫിക്കറ്റ്\nനീട്ടി വെക്കാൻ സഹായിക്കും.', topics.CTAS['esop'][1], theme='faq',
 cap_ml='എക്സർസൈസ് ചെയ്യുമ്പോൾ നികുതി എങ്ങനെ വരുന്നു? ഐഎംബി സർട്ടിഫിക്കറ്റിന്റെ പ്രയോജനം എന്താണ്?',
 cap_en='Tax at exercise is calculated on the value difference, with deferral options for eligible entities.',
 cap_mg='Exercise cheyyumbol nikuthi engane varunnu? IMB certificateinte prayojanam enthanu?')

duo('esd154', 'key_hire', 'B', 'classroom', 'പ്രധാന ജോലിക്കാരന് നൽകിയ ഓഫർ', [('A', 'wide', 'ആദർശേ, കമ്പനി ഡയറക്ടർമാരുടെ ബോർഡ് മാത്രം തീരുമാനിച്ചു.'), ('V', 'V', 'നിമ്മീ, ഈ തീരുമാനം മാത്രം വെച്ച് ഓപ്ഷൻ കൊടുക്കാമോ?'), ('A', 'A', 'ഇല്ല, ഓഹരി ഉടമകളുടെ പ്രത്യേക അനുമതി വേണം.'), ('V', 'wide', 'നിയമപ്രകാരം സ്പെഷ്യൽ റെസല്യൂഷൻ നിർബന്ധമാണ്.')],
 'ബോർഡ് തീരുമാനം പോരാ,\nഓഹരി ഉടമകളുടെ അനുമതി വേണം.', topics.CTAS['esop'][0], theme='crm',
 cap_ml='ബോർഡ് മീറ്റിംഗിൽ മാത്രം പാസാക്കിയാൽ പോേരാ? നിയമപരമായ അനുമതികൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ റീൽ നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='A board decision alone is not enough; shareholder approval is mandatory.',
 cap_mg='Board meetingil mathram pasakkiyal pora? Niyamaparama anumatikal enthennu nokku. Indu suhruthinu ayachu kodukku.')
