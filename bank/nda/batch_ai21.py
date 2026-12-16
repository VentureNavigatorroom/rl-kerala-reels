# nda: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd132', 'employee_nda', 'A', 'office', 'ജോലിയിൽ നിന്ന് പോയാൽ\nഎന്റെ ഐഡിയ അവർ ഉപയോഗിക്കുമോ\nNDA എന്ത് കാർഡ്?', [('A', 'wide', 'രാഹുലേ, പുതിയ ജീവനക്കാരന് NDA ഒപ്പിടുമ്പോൾ ഒരേ പേഡ് പേപ്പറിൽ തന്നെയാണോ?'), ('V', 'V', 'നേഹ, അത് കോടതിയിൽ നിൽക്കില്ല. ഓരോ സംസ്ഥാനത്തിനും സ്റ്റാമ്പ് നിർണായകം.'), ('A', 'A', 'കേരളത്തിലെ സ്റ്റാമ്പ് നിയമം കണക്കിലെടുത്ത് വരട്ടേണ്ടത് ആൻഡിഎ.'), ('V', 'wide', 'ഓർമ്മിക്കൂ, സാധാരണ പേപ്പറല്ല, നിയമപരമായ രേഖയാണ്.')],
 'നിയമ ബലമുള്ളത്\nസാധുവായ NDA യാണ്', topics.CTAS['nda'][0], theme='faq',
 cap_ml='പലരും സാധാരണ പേപ്പറിൽ NDA ഒപ്പിടുന്നു. അത് കോടതിയിൽ ബാധകമല്ല. സംസ്ഥാന സ്റ്റാമ്പ് നിയമം പാലിച്ചുള്ള രേഖ മാത്രമേ നിയമപരമായി നിൽക്കൂ. നിങ്ങളുടെ ടീമിന്റെ NDA ശരിയാണോ?',
 cap_en="Many sign NDAs on plain paper. It may be invalid in court. Only documents following state stamp laws are legally enforceable. Is your team's NDA valid?",
 cap_mg='Palaram sanadharaana paperil NDA oppidoonu. Ath kodayil badhakanalla. Samsthana stamp niyamam paalichulla rekha mathramayee niyamaparaagal nilkku. Ningalude team-ude NDA shariyanoo?')

duo('ndd133', 'founder_pitching', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ ഓഫീസിൽ പോകുമ്പോൾ\nNDA ഒപ്പിടാൻ ചോദിക്കേണ്ടോ?\nഇതാണ് യഥാർത്ഥം', [('A', 'wide', 'ശ്യാമേ, പിച്ച് നാളെക്കാണ്. ഇൻവെസ്റ്റർ NDA ഒപ്പിടാൻ വിസമ്മിച്ചു. ഡെക്ക് കാണിക്കാം?'), ('V', 'V', 'ആര്യേ, ഇൻവെസ്റ്റർമാർ പലരും പിച്ച് ഘട്ടത്തിൽ NDA ഒപ്പിടില്ല. അത് സാധാരണമാണ്.'), ('A', 'A', 'ഐഡിയ മാത്രം വേണ്ട, എംവിപി കൂടിയുള്ള ഡെക്കാണ് ശക്തി.'), ('V', 'wide', 'NDA ഇല്ലാതെതന്നെ മൂല്യം തെളിയിക്കാം.')],
 'ഐഡിയയല്ല\nഎക്സിക്യൂഷൻ എല്ലാം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്ററുകൾ പലരും പിച്ച് ഘട്ടത്തിൽ NDA ഒപ്പിടില്ല. ഇത് സാധാരണ പ്രാക്ടീസ് ആണ്. നിങ്ങളുടെ ബിസിനസ് മൂല്യം എക്സിക്യൂഷൻ വഴി തെളിയിക്കണം. നിങ്ങളുടെ പിച്ച് ഡെക്ക് സൂക്ഷ്മമാണോ?',
 cap_en='Many investors refuse NDAs at the pitch stage. This is a common practice. You must prove business value through execution, not just the idea. Is your pitch deck sensitive-safe?',
 cap_mg='Investorkal palram pitch ghattathil NDA oppithill. Ath sadharana practice aanu. Ningalude business modalum execution vazhi theliyichanam. Ningalude pitch deck saakshamanoo?')

duo('ndd134', 'vendor_supplier', 'A', 'office', 'സപ്ലയർക്ക് ഡിസൈൻ അയക്കുമ്പോൾ\nNDA ഒപ്പിടാൻ ആവശ്യമുണ്ടോ?\nഇത് കൂടാതെ ഒന്നിനും', [('A', 'wide', 'രാഹുലേ, സപ്ലയറിന് ഡിസൈൻ അയക്കും മുമ്പ് NDA വേണോ? അവർ ചോദിച്ചു.'), ('V', 'V', 'നേഹ, ശരിയാണ്. പക്ഷേ, അത് പരസ്പരം (മ്യൂച്വൽ) ആയിരിക്കണം.'), ('A', 'A', 'അവരുടെ ഫോർമുലയും നിങ്ങളുടെ ഡിസൈനും രണ്ടും സേഫ് ആകണം.'), ('V', 'wide', 'രണ്ട് വശങ്ങളും സംരക്ഷിക്കുന്ന NDA ഏറ്റവും നല്ലത്.')],
 'രണ്ട് വശവും\n സേഫ് ആക്കണം', topics.CTAS['nda'][0], theme='new',
 cap_ml='സപ്ലയർക്ക് ഡിതാ അയക്കുമ്പോൾ NDA ആവശ്യമാണ്. അത് ഏകോപന പ്രകടനം (മ്യൂച്വൽ) ആയിരിക്കണം. നിങ്ങളുടെയും അവരുടെയും റഹസ്യങ്ങൾ രണ്ടും സുരക്ഷിതമാകണം. നിങ്ങളുടെ സപ്ലയർ കരാറുകൾ സുരക്ഷിതമാണോ?',
 cap_en='You need an NDA before sharing data with suppliers. It should be mutual. Both your secrets and theirs need protection. Are your supplier agreements secure?',
 cap_mg='Supplier-kku data ayakkumpole NDA avashyam. Ath mutual aayirkkunnam. Ningaludeum avaludeum rahasyangal randum surakshithamaakanam. Ningalude supplier kararukal surakshithamaano?')

duo('ndd135', 'agency_client', 'B', 'metro', 'ക്ലയന്റിന്റെ ഡാറ്റ ഒപ്പിടാൻ\nNDA വേണോ? അതോ\nപോർട്ട്ഫോളിയോ മാത്രമേ?', [('A', 'wide', 'കിരണേ, ക്ലയന്റിന്റെ NDA വായിക്കാതെ ഒപ്പിട്ടു. ഇപ്പോൾ കുടുങ്ങിയത് ഞാൻ.'), ('V', 'V', "അഞ്ജലീ, NDA-യിലെ 'കൺഫിഡൻഷ്യൽ ഇൻഫർമേഷൻ' ഭാഗം ശ്രദ്ധിക്കണം."), ('A', 'A', 'പോർട്ട്ഫോളിയോയിൽ ഉൾപ്പെടുത്താനാവാത്ത വിവരങ്ങൾ അതോടെ മാത്രം.'), ('V', 'wide', 'എല്ലാ ക്ലയന്റുമായി ഉള്ള വിവരങ്ങളും സേഫ് ആയിരിക്കണം.')],
 'വായിച്ചിട്ടേ\nഒപ്പിടൂ', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ക്ലയന്റിന്റെ NDA വായിക്കാതെ ഒപ്പിടരുത്. കൺഫിഡൻഷ്യൽ ഇൻഫർമേഷൻ എന്തെല്ലാം എന്നത് വ്യക്തമാക്കണം. പോർട്ട്ഫോളിയോ സുരക്ഷിതമാക്കാൻ ഇത് അത്യാവശ്യമാണ്. നിങ്ങൾ NDA വായിച്ചിട്ടുണ്ടോ?',
 cap_en="Don't sign a client's NDA without reading it. Define what constitutes confidential information clearly. This is vital for portfolio safety. Have you read your NDA?",
 cap_mg='Client-ude NDA vaayikkathe oppidarathu. Confidential information enthellam ennu vyakthamaakanam. Portfolio surakshithamaakkan ith atyavashyam. Ngingal NDA vaayichittundo?')

duo('ndt137', 'founder_pitching', 'B', 'home', '3 കാര്യം:\nNDA വെറും പേപ്പർ അല്ല\nഇത് ചെയ്യൂ', [('A', 'wide', 'അരുണേ, NDA വെറും പേപ്പർ അല്ല, നിയമപരമായ രേഖയാണ്.'), ('V', 'V', 'സ്നേഹേ, സ്റ്റാമ്പ് പേപ്പറിൽ ഒപ്പിടണം, സാധാരണ പേപ്പർ പോരാ.'), ('A', 'A', 'കൺഫിഡൻഷ്യൽ ഇൻഫർമേഷൻ വ്യക്തമായി നിർവചിക്കണം.'), ('V', 'wide', 'ഇതെല്ലാം ശരിയാക്കിയാൽ മാത്രം അത് ബാധകമായി.')],
 'നിയമ ബലമുള്ള\nNDA മാത്രം', topics.CTAS['nda'][1], theme='tip',
 cap_ml='NDA വെറും പേപ്പർ അല്ല. സ്റ്റാമ്പ് പേപ്പറിൽ ഒപ്പിടണം. കൺഫിഡൻഷ്യൽ ഇൻഫർമേഷൻ വ്യക്തമായി നിർവചിക്കണം. ഇതെല്ലാം ശരിയാക്കിയാൽ മാത്രം അത് ബാധകമായി. നിങ്ങളുടെ NDA ശരിയാണോ?',
 cap_en='NDA is not just paper. Sign it on stamp paper. Define confidential info clearly. Only then is it enforceable. Is your NDA correct?',
 cap_mg='NDA verum paper allu. Stamp paperil oppidonam. Confidential information vyakthamaagal nirvachikkunam. Ithellanu shariyakkiyal mathram ath badhakaamayi. Ningalude NDA shariyano?')

