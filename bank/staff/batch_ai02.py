# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad031', 'staff_left', 'A', 'home', 'ലാപ്ടോപ്പും ഡാറ്റയും തിരികെ തന്നില്ലേ?', [('A', 'wide', 'അരുണേ, സ്റ്റാഫ് ജോലി വിട്ടു പോയിട്ടും ലാപ്ടോപ്പ് തന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, കമ്പനി ഡാറ്റയും അക്കൗണ്ടും ഒക്കെ അവിടെയുണ്ടോ?'), ('A', 'A', 'കരാറിൽ ലാപ്ടോപ്പും ഡാറ്റയും മടക്കാനുള്ള വ്യവസ്ഥ വേണം.'), ('V', 'wide', 'പോരുമ്പോൾ എല്ലാം തിരികെ വാങ്ങി വെക്കുക.')],
 'കരാറിൽ വ്യക്തത വേണം\nഡാറ്റ സുരക്ഷിതമാക്കുക', topics.CTAS['staff'][1], theme='faq',
 cap_ml='സ്റ്റാഫ് ജോലി വിട്ടുപോകുമ്പോൾ കമ്പനി ലാപ്ടോപ്പും ഡാറ്റയും അക്കൗണ്ടുകളും തിരികെ വാങ്ങാൻ മറക്കരുത്. ഇതുപോലെ ആരെങ്കിലും ബുദ്ധിമുട്ടിച്ചിട്ടുണ്ടോ?',
 cap_en='Remember to take back company laptops, data, and accounts when staff leave. Has anyone troubled you like this?',
 cap_mg='Staff joli vittupokumbol company laptopum datayum accountukalum thirike vaangaan marakkarathu. Ithupole aarengilum budhimuttichittundo?')

duo('sad032', 'tech_team', 'A', 'library', 'ഡെവലപ്പർ ചെയ്ത കോഡ് ആരുടേത്?', [('A', 'wide', 'അനൂപേ, സ്റ്റാഫ് ജോലി സമയത്ത് ചെയ്ത വർക്ക് അവരുടെയാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, നമ്മൾ ശമ്പളം കൊടുത്തില്ലേ പിന്നെന്താ?'), ('A', 'A', 'കമ്പനിയിൽ ജോലി ചെയ്യുമ്പോൾ ഉണ്ടാക്കുന്ന ഐപി കമ്പനിയുടേതാണ്.'), ('V', 'wide', 'കരാറിൽ ഇത് കൃത്യമായി എഴുതി വെക്കണം.')],
 'ഐപി അവകാശം കമ്പനിക്ക്\nകരാറിൽ എഴുതുക', topics.CTAS['staff'][0], theme='new',
 cap_ml='ജോലി സമയത്ത് സ്റ്റാഫ് ഉണ്ടാക്കുന്ന കോഡും ഡിസൈനും കമ്പനിക്ക് സ്വന്തമാണ്. കരാറിൽ ഇത് കൃത്യമായി ചേർക്കണം. നിങ്ങളുടെ ടീമുമായി ഇത് സംസാരിച്ചിട്ടുണ്ടോ?',
 cap_en='Code and design created by staff during work hours belong to the company. This must be written in the agreement. Have you discussed this with your team?',
 cap_mg='Joli samayathu staff undaakkunna codum designum companyku santhamanu. Kararil ithu krithyamayi chernam. Ningalude teamumaayi ithu samsarichittundo?')
