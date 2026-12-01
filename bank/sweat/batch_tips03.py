# sweat tips 03 (2 Dec, 04:17 slot), theme="tip", duo3d. Facts only from topics.FACTS_SWEAT. Never sweat equity for an agency, never "no tax", no standard %, no company value.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CD, CW = topics.CTA_DEVSHARE, topics.CTA_SWEAT

duo('swt006', 'advisor_equity', 'A', 'hotellobby', 'അഡ്വൈസർക്ക്\nഷെയർ കൊടുക്കും\nമുമ്പ് 3 ചോദ്യം', [
 ('A', 'wide', 'ജെയ്സണേ, ഒരു സീനിയർ ബിസിനസുകാരൻ അഡ്വൈസർ ആകാം എന്ന് പറഞ്ഞു. ഷെയർ ചോദിച്ചു.'),
 ('V', 'V', 'നീതൂ, മൂന്ന് ചോദ്യം. എന്ത് സഹായം, എത്ര തവണ എന്ന് എഴുതിയിട്ടുണ്ടോ?'),
 ('A', 'A', 'ഇല്ല. രണ്ടാമത്തേത്?'),
 ('V', 'V', 'ആകെ അഡ്വൈസർ ഷെയറിന് ഒരു പരിധി. മൂന്നാമത്, സഹായിക്കുന്ന കാലത്ത് മാത്രം വെസ്റ്റ് ആകണം.'),
 ('A', 'wide', 'സഹായം നിന്നാൽ ഷെയറും നിൽക്കും.')],
 'സഹായം നിന്നാൽ\nഷെയറും നിൽക്കും', CW, theme='tip',
 cap_ml='അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കും മുമ്പ്: എന്ത് സഹായം, എത്ര തവണ എന്ന് എഴുതൂ; എല്ലാ അഡ്വൈസർമാർക്കും കൂടി ഒരു പരിധി വെക്കൂ; സഹായിക്കുന്ന കാലത്ത് മാത്രം ഷെയർ വെസ്റ്റ് ആകട്ടെ. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Before giving an advisor equity: write down what help and how often, set a cap on total advisor equity, and let it vest only while they actually help. Save this.",
 cap_mg='Advisor-kku share kodukkum mumpu: enthu sahaayam, ethra thavana ennu ezhuthu; ella advisor-maarkkum koodi oru paridhi vekku; sahaayikkunna kaalathu maathram share vest aakatte. Ithu save cheyyu.')

duo('swt007', 'tech_cofounder', 'B', 'garage', 'എന്താണ്\nവെസ്റ്റിംഗ് ക്ലിഫ്?\n20 സെക്കൻഡിൽ', [
 ('A', 'wide', 'ജിതിനേ, കരാറിൽ ഒരു വർഷത്തെ ക്ലിഫ് എന്ന് കണ്ടു. എന്താ അത്?'),
 ('V', 'V', 'ഐശ്വര്യേ, ക്ലിഫ് എന്നാൽ ആദ്യത്തെ ഒരു കാലയളവ്. അത് തീരും മുമ്പ് പോയാൽ ഒരു ഷെയറും സ്വന്തമാകില്ല.'),
 ('A', 'A', 'ക്ലിഫ് കഴിഞ്ഞാൽ?'),
 ('V', 'V', 'അതുവരെയുള്ള ഭാഗം ഒന്നിച്ച് വെസ്റ്റ് ആകും. ബാക്കി പതുക്കെ, കരാർ പറയുന്ന പോലെ.'),
 ('A', 'wide', 'ഒരുമിച്ച് നിൽക്കുമോ എന്ന് നോക്കാനുള്ള സമയം.')],
 'ക്ലിഫ്: ഒരുമിച്ച്\nനിൽക്കുമോ എന്ന പരീക്ഷ', CW, theme='tip',
 cap_ml='വെസ്റ്റിംഗ് ക്ലിഫ്: ആദ്യത്തെ ഒരു കാലയളവ്. അതിനു മുമ്പ് പോയാൽ ഷെയർ ഒന്നും സ്വന്തമാകില്ല; ക്ലിഫ് കഴിഞ്ഞാൽ അതുവരെയുള്ള ഭാഗം ഒന്നിച്ച്, ബാക്കി കരാർ പറയുന്ന പോലെ. നിങ്ങളുടെ കരാറിൽ ക്ലിഫ് ഉണ്ടോ?',
 cap_en="What is a vesting cliff? A first period: leave before it ends and no shares are earned; once it passes, that portion vests at once and the rest follows the agreement. Does your agreement have one?",
 cap_mg='Vesting cliff: aadyatthe oru kaalayalavu. Athinu mumpu poyaal share onnum swanthamaakilla; cliff kazhinjaal athuvareyulla bhaagam onnicchu, baakki karaar parayunna pole. Ningalude karaaril cliff undo?')

duo('swt008', 'dev_for_equity', 'A', 'home', 'ഷെയർ കിട്ടിയ\nഡെവലപ്പർ, കൂടെ\nഎതിരാളിക്കും പണി', [
 ('A', 'wide', 'അരുണേ, നമുക്ക് ഷെയർ വാങ്ങിയ ഡെവലപ്പർ ഇപ്പോൾ എതിരാളിക്കും ആപ്പ് ഉണ്ടാക്കുന്നു.'),
 ('V', 'V', 'സ്നേഹേ, കരാറിൽ രഹസ്യം സൂക്ഷിക്കലും, കൂടെയുള്ള കാലത്ത് ക്ലയന്റുകളെ കൊണ്ടുപോകില്ല എന്ന വ്യവസ്ഥയും ഉണ്ടോ?'),
 ('A', 'A', 'പോയ ശേഷം ഒന്നും ചെയ്യാൻ പാടില്ല എന്ന് എഴുതിയാലോ?'),
 ('V', 'V', 'പോയ ശേഷമുള്ള മത്സര നിരോധനം വ്യക്തികളുടെ കാര്യത്തിൽ പൊതുവെ നിലനിൽക്കില്ല. ബന്ധമുള്ള കാലത്തെ നിബന്ധനകളാണ് ശക്തി.'),
 ('A', 'wide', 'കൂടെയുള്ളപ്പോൾ എഴുതൂ, പോയ ശേഷം അല്ല.')],
 'കൂടെയുള്ളപ്പോൾ\nഎഴുതൂ', CD, theme='tip',
 cap_ml='ഷെയർ കൊടുക്കുന്ന ഡെവലപ്പറുടെ കരാറിൽ: രഹസ്യം സൂക്ഷിക്കൽ, ബന്ധമുള്ള കാലത്ത് ക്ലയന്റുകളെയും സ്റ്റാഫിനെയും കൊണ്ടുപോകില്ല എന്ന വ്യവസ്ഥ. പോയ ശേഷമുള്ള മത്സര നിരോധനം വ്യക്തികളുടെ കാര്യത്തിൽ പൊതുവെ നിലനിൽക്കില്ല. പൊതുവായ വിവരം മാത്രം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Developer who got shares is now also building for a competitor? Protect yourself during the relationship: confidentiality and no taking clients or staff while they work with you. Post-term non-competes on individuals are generally void. General information only. Save this.",
 cap_mg='Share kodukkunna developer-inte karaaril: rahasyam sookshikkal, bandhamulla kaalathu client-ukaleyum staff-ineyum kondupokilla enna vyavastha. Poya shesham ulla mathsara vilakku vyakthikalude kaaryatthil pothuve nilanilkkilla. Pothuvaaya vivaram maathram. Ithu save cheyyu.')

duo('swt009', 'agency_equity', 'B', 'canteen', '"പണിയുടെ മൂല്യം\nഞങ്ങൾ പറയും"\nഏജൻസി', [
 ('A', 'wide', 'അമലേ, ഏജൻസി പറയുന്നു അവരുടെ പണിക്ക് വലിയ മൂല്യം ഉണ്ട്, അതിനൊത്ത ഷെയർ വേണം എന്ന്.'),
 ('V', 'V', 'ആതിരേ, പണിയുടെ മൂല്യത്തെ ചൊല്ലിയാണ് മിക്ക തർക്കവും. ആദ്യം എന്തൊക്കെ പണി എന്ന് പട്ടിക എഴുതൂ.'),
 ('A', 'A', 'പിന്നെ മൂല്യം?'),
 ('V', 'V', 'ഷെയർ കൊടുക്കുന്നെങ്കിൽ ശരിയായ വാല്യുവേഷനും അനുമതികളും വേണം. അല്ലെങ്കിൽ പണവും ചെറിയ വെസ്റ്റിംഗ് പങ്കും.'),
 ('A', 'wide', 'വാക്കല്ല, പട്ടികയും വാല്യുവേഷനും.')],
 'വാക്കല്ല, പട്ടികയും\nവാല്യുവേഷനും', CD, theme='tip',
 cap_ml='ഏജൻസി "ഞങ്ങളുടെ പണിക്ക് വലിയ മൂല്യം" എന്ന് പറയുമ്പോൾ: ആദ്യം പണിയുടെ പട്ടിക എഴുതൂ. ഷെയർ കൊടുക്കുന്നെങ്കിൽ ശരിയായ വാല്യുവേഷനും (മൂല്യനിർണ്ണയം) അനുമതികളും; അല്ലെങ്കിൽ പണവും ചെറിയ വെസ്റ്റിംഗ് പങ്കും. സ്വെറ്റ് ഇക്വിറ്റി ഏജൻസിക്ക് പറ്റില്ല. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Agency says its work is worth a lot and wants matching equity? Most disputes are about what the work was worth. List the work first; if you issue shares, get a proper valuation and approvals, or use cash plus a small vesting stake. Sweat equity is not for agencies. Save this.",
 cap_mg='Agency "njangalude panikku valiya moolyam" ennu parayumbol: aadyam paniyude pattika ezhuthu. Share kodukkunnenkil shariyaaya valuation-um anumathikalum; allenkil panavum cheriya vesting pankum. Sweat equity agency-kku pattilla. Ithu save cheyyu.')
