# esop tips 02 (30 Nov, 04:17 slot), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_ESOP, CTA_OPTIONS = topics.CTA_ESOP, topics.CTA_OPTIONS

duo('est002', 'esop_employee', 'A', 'office', 'പെർക്വിസിറ്റ്\nഎന്നാൽ\nഎന്ത്?', [('A', 'wide', 'രാഹുലേ, ESOP എക്സർസൈസ് ചെയ്തപ്പോൾ ശമ്പളത്തിൽ പെർക്വിസിറ്റ് എന്ന് കണ്ടു.'), ('V', 'V', 'നേഹേ, ശമ്പളത്തിന് പുറമെ ജോലിയുടെ ഭാഗമായി കിട്ടുന്ന നേട്ടം. നികുതിയിൽ അത് ശമ്പളമായി കൂട്ടും.'), ('A', 'A', 'ESOP-ൽ എത്ര?'), ('V', 'V', 'എക്സർസൈസ് ദിവസം ഷെയറിന്റെ ഫെയർ വാല്യൂ, മൈനസ് നിങ്ങൾ അടച്ച നിരക്ക്. ആ വ്യത്യാസം.'), ('A', 'wide', 'പണം കയ്യിൽ വന്നില്ലെങ്കിലും നികുതി വരാം.'), ('V', 'wide', 'ഷെയർ കിട്ടുമ്പോൾ തന്നെ നികുതി.')],
 'ഷെയർ കിട്ടുമ്പോൾ\nതന്നെ നികുതി', CTA_OPTIONS, theme='tip',
 cap_ml='പെർക്വിസിറ്റ് എന്നാൽ ജോലിയുടെ ഭാഗമായി കിട്ടുന്ന നേട്ടം, നികുതിയിൽ ശമ്പളമായി കണക്കാക്കും. ESOP എക്സർസൈസ് ചെയ്യുമ്പോൾ ഫെയർ വാല്യൂവും നിങ്ങൾ അടച്ച നിരക്കും തമ്മിലുള്ള വ്യത്യാസമാണ് പെർക്വിസിറ്റ്. നിങ്ങൾ ഇത് അറിഞ്ഞിരുന്നോ?',
 cap_en='A perquisite is a benefit you get as part of your job, taxed as salary. When you exercise ESOPs, the difference between the share’s fair value and the exercise amount you pay is the perquisite. Did you know?',
 cap_mg='Perquisite ennaal joliyude bhaagamaayi kittunna nettam, nikuthiyil shambalamaayi kanakkaakkum. ESOP exercise cheyyumbol fair valueum ningal adacha nirakkum thammilulla vyathyaasamaanu perquisite. Ningal ithu arinjirunno?')

duo('est003', 'first_hires', 'B', 'library', 'ESOP\nഷെയർ അല്ല:\n3 വ്യത്യാസം', [('A', 'wide', 'അനൂപേ, ESOP കിട്ടി, ഞാൻ ഇപ്പോൾ ഷെയർഹോൾഡർ ആണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല. ഒന്ന്, ഇപ്പോൾ ഉള്ളത് പിന്നീട് ഷെയർ വാങ്ങാനുള്ള അവകാശം മാത്രം.'), ('A', 'A', 'ബാക്കി രണ്ട്?'), ('V', 'V', 'രണ്ട്, വെസ്റ്റ് ആകും വരെ എക്സർസൈസ് പറ്റില്ല. മൂന്ന്, എക്സർസൈസ് ചെയ്ത് അടച്ചാലേ ഷെയർ നിങ്ങളുടേതാകൂ.'), ('A', 'wide', 'അപ്പോൾ ഓപ്ഷൻ ഒരു വാഗ്ദാനമാണ്, ഉടമസ്ഥതയല്ല.'), ('V', 'wide', 'ഓപ്ഷൻ ഒരു വാതിൽ മാത്രം.')],
 'ഓപ്ഷൻ\nഒരു വാതിൽ മാത്രം', CTA_ESOP, theme='tip',
 cap_ml='ESOP കിട്ടിയാൽ ഉടൻ ഷെയർഹോൾഡർ ആകില്ല: പിന്നീട് ഷെയർ വാങ്ങാനുള്ള അവകാശം മാത്രം, വെസ്റ്റിംഗ് കഴിഞ്ഞേ എക്സർസൈസ്, എക്സർസൈസ് ചെയ്ത് അടച്ചാലേ ഷെയർ. നിങ്ങളുടെ ഗ്രാന്റ് ലെറ്റർ വായിച്ചോ?',
 cap_en='Getting ESOPs does not make you a shareholder yet: it is only a right to buy shares later, you can exercise only after vesting, and the shares are yours only once you exercise and pay. Have you read your grant letter?',
 cap_mg='ESOP kittiyaal udan shareholder aakilla: pinneedu share vaangaanulla avakaasham maathram, vesting kazhinje exercise, exercise cheythu adachaale share. Ningalude grant letter vaayicho?')

duo('est004', 'esop_employee', 'A', 'hospital', 'IMB\nസർട്ടിഫിക്കറ്റ്\nഎന്നാൽ എന്ത്?', [('A', 'wide', 'ജോസഫേ, ESOP നികുതി മാറ്റിവെക്കാൻ IMB സർട്ടിഫിക്കറ്റ് വേണമെന്ന്. അതെന്താ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡ്. യോഗ്യതയുള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് ടാക്സ് ഹോളിഡേയ്ക്കുള്ള സർട്ടിഫിക്കറ്റ് അവരാണ് നൽകുന്നത്.'), ('A', 'A', 'DPIIT ഉണ്ടല്ലോ, മതിയോ?'), ('V', 'V', 'പോരാ. DPIIT കേന്ദ്രത്തിന്റെ സ്റ്റാർട്ടപ്പ് അംഗീകാരം മാത്രം. IMB സർട്ടിഫിക്കറ്റ് വേറെ കിട്ടണം.'), ('A', 'wide', 'ആദ്യം കമ്പനിയോട് ചോദിക്കാം, അതുണ്ടോ എന്ന്.'), ('V', 'wide', 'DPIIT വാതിൽ, IMB താക്കോൽ.')],
 'DPIIT വാതിൽ,\nIMB താക്കോൽ', CTA_OPTIONS, theme='tip',
 cap_ml='IMB (ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡ്) സർട്ടിഫിക്കറ്റുള്ള യോഗ്യതയുള്ള സ്റ്റാർട്ടപ്പുകളിലെ ജീവനക്കാർക്കാണ് ESOP എക്സർസൈസിലെ നികുതി മാറ്റിവെക്കാൻ കഴിയുക (ഇൻകം ടാക്സ് ആക്ട് 2025 സെക്ഷൻ 140, മുമ്പ് 80-IAC). DPIIT അംഗീകാരം മാത്രം പോരാ. നിങ്ങളുടെ കമ്പനിക്ക് ഇതുണ്ടോ?',
 cap_en='Only employees of eligible startups holding the Inter-Ministerial Board (IMB) certificate (Section 140 of the Income-tax Act, 2025, earlier 80-IAC) can defer the tax at ESOP exercise. DPIIT recognition alone is not enough. Does your company have it?',
 cap_mg='IMB certificate ulla yogyathayulla startupukalile jeevanakkaarkkaanu ESOP exerciseile nikuthi maattivekkaan kazhiyuka. DPIIT angeekaaram maathram poraa. Ningalude companykku ithundo?')

duo('est005', 'key_hire', 'B', 'beach', 'ESOP\nഎഴുതി വാങ്ങേണ്ട\n4 കാര്യം', [('A', 'wide', 'നിഖിലേ, പുതിയ ജോലിയിൽ ESOP തരാമെന്ന് പറഞ്ഞു. എന്ത് എഴുതി വാങ്ങണം?'), ('V', 'V', 'ദിവ്യേ, ഒന്ന്, എത്ര ഓപ്ഷൻ. രണ്ട്, വെസ്റ്റിംഗ് ഷെഡ്യൂൾ.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'മൂന്ന്, എക്സർസൈസ് നിരക്കും സമയപരിധിയും. നാല്, ജോലി വിട്ടാൽ വെസ്റ്റ് ആയവയ്ക്ക് എന്ത് സംഭവിക്കും.'), ('A', 'wide', 'ഇതെല്ലാം ഗ്രാന്റ് ലെറ്ററിൽ, സ്കീം അനുസരിച്ച്.'), ('V', 'wide', 'വാക്കല്ല, ലെറ്റർ.')],
 'വാക്കല്ല,\nലെറ്റർ', CTA_ESOP, theme='tip',
 cap_ml='ESOP ഓഫറിൽ എഴുതി വാങ്ങേണ്ട 4 കാര്യം: ഓപ്ഷനുകളുടെ എണ്ണം, വെസ്റ്റിംഗ് ഷെഡ്യൂൾ, എക്സർസൈസ് നിരക്കും സമയപരിധിയും, ജോലി വിട്ടാൽ എന്ത് സംഭവിക്കും. ഇതെല്ലാം കമ്പനിയുടെ ESOP സ്കീം അനുസരിച്ചുള്ള ഗ്രാന്റ് ലെറ്ററിൽ വേണം. നിങ്ങളുടേതിൽ ഇതുണ്ടോ?',
 cap_en='Four things to get in writing with an ESOP offer: number of options, vesting schedule, exercise amount and deadline, and what happens to vested options if you leave. All of it belongs in a grant letter under the company’s ESOP scheme. Does yours have them?',
 cap_mg='ESOP offeril ezhuthi vaangenda 4 kaaryam: optionukalude ennam, vesting schedule, exercise nirakkum samayaparidhiyum, joli vittaal enthu sambhavikkum. Ithellaam grant letteril venam. Ningaludethil ithundo?')
