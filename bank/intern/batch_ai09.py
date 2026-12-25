# intern: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd064', 'student_interns', 'A', 'office', 'ഇന്റേൺഷിപ്പ് കഴിഞ്ഞു;\nസർട്ടിഫിക്കറ്റ് മാത്രം പോരാ', [('A', 'wide', 'രാഹുലേ, കോളേജിൽ കൊടുക്കാൻ വെറും സർട്ടിഫിക്കറ്റ് മതിയോ?'), ('V', 'V', 'നേഹ, അത് മാത്രം പോരാ, കൂടെ ലേണിംഗ് പ്ലാൻ കൂടി വേണം.'), ('A', 'A', 'എന്തൊക്കെ കാര്യങ്ങളാണ് അവിടെ പഠിച്ചതെന്ന് അതിൽ എഴുതണം.'), ('V', 'wide', 'മെന്ററുടെ പേരും ഒപ്പും ഉണ്ടെന്ന് ഉറപ്പുവരുത്തണേ.')],
 'ലേണിംഗ് പ്ലാൻ കൂടി\nകൈവശം വെക്കുക', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റ് മാത്രം കൊണ്ട് കാര്യമില്ല. നിങ്ങൾ അവിടെ എന്തൊക്കെ പഠിച്ചു എന്നതിന്റെ കൃത്യമായ രേഖ കൂടി കോളേജുകൾ ചോദിക്കാറുണ്ട്. നിങ്ങളുടെ മെന്ററുടെ വിവരങ്ങളും ഇതിൽ ഉൾപ്പെടുത്തണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Just an internship certificate is not enough. You also need a learning plan and mentor details for college submissions. What doubts do you have about this? Comment below and we will make a reel for the best questions.',
 cap_mg='Internship certificate mathram kondu karyamilla. Ningal avide enthokke padichu ennathinte krithyamaya rekha koodi colleges chodikkaarundu. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('ixd065', 'free_labour_trap', 'B', 'metro', 'ഇന്റേൺ എന്ന പേരിൽ\nഫുൾടൈം ജോലി ചെയ്യിക്കുന്നുണ്ടോ?', [('A', 'wide', 'കിരണേ, ആറ് മാസമായി ഇന്റേൺ ആയിട്ട്, ഫുൾടൈം ജോലിയാണ്.'), ('V', 'V', 'അഞ്ജലീ, സ്റ്റൈപെൻഡ് ഒന്നും കിട്ടുന്നില്ലേ?'), ('A', 'A', 'ഇല്ല, പഠിക്കാൻ വേണ്ടിയാണെന്നാണ് അവർ പറയുന്നത്.'), ('V', 'wide', 'ഇതിനെ ഫ്രീ ലേബർ എന്ന് പറയും, കൃത്യമായി പ്രതിഫലം നൽകണം.')],
 'ഇന്റേൺഷിപ്പ് എന്നാൽ\nസൗജന്യ ജോലിയല്ല', topics.CTAS['intern'][0], theme='faq',
 cap_ml='ഇന്റേൺ എന്ന പേരിൽ ഒരാളെക്കൊണ്ട് ദീർഘകാലം പ്രതിഫലം ഇല്ലാതെ ജോലി ചെയ്യിക്കുന്നത് നിയമപരമല്ല. അർഹമായ സ്റ്റൈപെൻഡ് നൽകാൻ ബിസിനസുകൾ ശ്രദ്ധിക്കണം. ഈ വിവരം അറിയാത്ത സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Using interns for long-term full-time work without pay is considered free labour. Businesses must ensure fair stipends are paid. Send this to a friend who needs to know this.',
 cap_mg='Intern enna peril oraale kondu deerghakaalam prathiphalam illathe joli cheyyippunnathu niyamaparamalla. Ee vivaram ariyatha suhruthinu ithu ayachu kodukkoo.')

duo('ixd066', 'apprentice_trade', 'A', 'rooftop', 'അപ്രന്റിസിനെ വെക്കാൻ\nസർക്കാർ സഹായം!', [('A', 'wide', 'ശ്യാമേ, അപ്രന്റിസിനെ വെക്കാൻ വലിയ ചെലവ് വരുമോ?'), ('V', 'V', 'ആര്യേ, NAPS വഴി സർക്കാർ സ്റ്റൈപെൻഡിന്റെ ഒരു ഭാഗം നൽകും.'), ('A', 'A', 'അത് എങ്ങനെയാണ് ബിസിനസിന് കിട്ടുക?'), ('V', 'wide', 'പണം നേരിട്ട് അപ്രന്റിസിന്റെ അക്കൗണ്ടിലേക്കാണ് വരുന്നത്.')],
 'NAPS വഴി\nആനുകൂല്യം നേടാം', topics.CTAS['intern'][1], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസിൽ അപ്രന്റിസിനെ നിയമിക്കുമ്പോൾ NAPS പദ്ധതി വഴി സ്റ്റൈപെൻഡിന്റെ 25 ശതമാനം സർക്കാർ നൽകും. ഇത് നേരിട്ട് അപ്രന്റിസിന്റെ അക്കൗണ്ടിലേക്കാണ് എത്തുക. കൂടുതൽ അറിയാൻ APPRENTICE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Under the NAPS scheme, the government shares 25% of the apprentice stipend. This amount is directly transferred to the apprentice's account. Comment APPRENTICE to learn more.",
 cap_mg='Ningalude businessil apprentice-ne niyami-kkumpol NAPS vazhi stipend-inte 25% sarkar nalkum. Kooduthal ariyan APPRENTICE ennu comment cheyyoo.')

duo('ixd067', 'intern_ip', 'B', 'library', 'ഇന്റേൺ ഉണ്ടാക്കിയ ലോഗോ\nഅവർക്ക് തന്നെ എടുക്കാമോ?', [('A', 'wide', 'അനൂപേ, ഇന്റേൺ ഉണ്ടാക്കിയ ലോഗോ അവർ കൊണ്ടുപോയി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ IP ക്ലോസ് ഉണ്ടായിരുന്നോ?'), ('A', 'A', 'അതിനെപ്പറ്റി ഒന്നും അതിൽ എഴുതിയിരുന്നില്ല.'), ('V', 'wide', 'ജോലിയുടെ അവകാശം കമ്പനിക്കാണെന്ന് മുൻകൂട്ടി എഴുതി വാങ്ങണം.')],
 'രചനകളുടെ അവകാശം\nരേഖാമൂലം ഉറപ്പാക്കൂ', topics.CTAS['intern'][0], theme='faq',
 cap_ml='ഇന്റേണുകൾ ചെയ്യുന്ന ജോലിയുടെയും ഡിസൈനുകളുടെയും അവകാശം കമ്പനിക്കായിരിക്കണം. ഇത് ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ കൃത്യമായി രേഖപ്പെടുത്തേണ്ടതുണ്ട്. നിങ്ങളുടെ ബിസിനസ് ഗ്രൂപ്പിലേക്ക് ഈ വീഡിയോ അയക്കൂ.',
 cap_en='Ownership of work and IP created by interns should stay with the company. This must be clearly stated in the internship letter. Send this video to your business group.',
 cap_mg='Interns cheyyunna joliyudeyum designs-inteyum avakasham companykk-ayirikkanam. Ee video ningalude business group-ilekku ayakkū.')

duo('ixd068', 'college_letter', 'A', 'classroom', 'കോളേജ് ആവശ്യപ്പെടുന്ന\nഇന്റേൺഷിപ്പ് ലെറ്റർ', [('A', 'wide', 'ആദർശേ, കോളേജിൽ കൊടുക്കാൻ വെറുമൊരു കത്ത് മതിയോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, അതിൽ ജോലി സമയവും കാലയളവും വേണം.'), ('A', 'A', 'സ്റ്റൈപെൻഡ് ഉണ്ടെങ്കിൽ അത് എഴുതേണ്ടതുണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, ഒപ്പം പഠിക്കാൻ പോകുന്ന കാര്യങ്ങളും വ്യക്തമാക്കണം.')],
 'വ്യക്തമായ കത്ത്\nകോളേജിൽ നൽകണം', topics.CTAS['intern'][0], theme='crm',
 cap_ml='കോളേജ് ആവശ്യങ്ങൾക്കായി നൽകുന്ന ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ ജോലി സമയം, കാലയളവ്, സ്റ്റൈപെൻഡ്, ലേണിംഗ് പ്ലാൻ എന്നിവ നിർബന്ധമാണ്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ, ഞങ്ങൾ മറുപടി നൽകാം.',
 cap_en='An internship letter for college must include work hours, duration, stipend, and the learning plan. Comment your doubts and we will reply.',
 cap_mg='College avashyangalkkayi nalkunna internship letter-il jolismayam, kaalayalavu ennivayunda-kanam. Ningalude samshayam comment cheyyoo.')

duo('ixt070', 'student_interns', 'B', 'office', '3 കാര്യം:\nഇന്റേൺഷിപ്പ് നൽകുന്നവർക്ക്', [('A', 'wide', 'രാഹുലേ, ഇന്റേണുകളെ എടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹ, ആദ്യം ഒരു മെന്ററെയും ലേണിംഗ് പ്ലാനും നൽകണം.'), ('A', 'A', 'രണ്ടാമതായി അവകാശം സംരക്ഷിക്കാൻ IP ക്ലോസ് വേണം.'), ('V', 'wide', 'മൂന്നാമതായി കൃത്യമായ ഇന്റേൺഷിപ്പ് ലെറ്റർ നൽകണം.')],
 'ചിട്ടയായ രീതിയിൽ\nഇന്റേൺഷിപ്പ് തുടങ്ങാം', topics.CTAS['intern'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ സ്ഥാപനത്തിൽ ഇന്റേണുകളെ നിയമിക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ മറക്കരുത്: മെന്റർ, IP ക്ലോസ്, കൃത്യമായ ലെറ്റർ. ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Don't forget these three things when hiring interns: a mentor, an IP clause, and a proper internship letter. Send this to a friend starting a business.",
 cap_mg='Ningalude sthapanathil interns-ne niyami-kkumpol ee moonnu karyangal marakkuruthu. Business thudangunna suhruthinu ithu ayachu kodukkoo.')

toon('ixx11', 'college_letter', 'B', {'A': 'ലക്ഷ്മി', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'കോളേജിൽ കൊടുക്കാൻ കത്ത്.\nസർട്ടിഫിക്കറ്റ് മാത്രം\nമതിയോ?', [('A', 'അമ്മൂമ്മേ, കോളേജിൽ കൊടുക്കാൻ ഇന്റേൺഷിപ്പ് സർട്ടിഫിക്കറ്റ് മാത്രം മതിയോ?'), ('B', 'അനു, സർട്ടിഫിക്കറ്റിനൊപ്പം ലേണിംഗ് പ്ലാനും ഹവേഴ്സും വ്യക്തമാക്കുന്ന ലെറ്റർ വേണം.'), ('A', 'അത് എന്തൊക്കെയാണ് അതിൽ എഴുതേണ്ടത്?'), ('B', 'സ്ഥിരമായി ചെയ്യുന്ന പഠനക്രമവും മെന്ററുടെ വിവരങ്ങളും കൃത്യമായി ചേർക്കണം.')],
 {'title': 'കോളേജ് ആവശ്യങ്ങൾ', 'rows': [('രേഖ', 'ഇന്റേൺഷിപ്പ് ലെറ്റർ'), ('വിവരം', 'ലേണിംഗ് പ്ലാൻ'), ('സഹായം', 'മെന്റർ')], 'total': ('ആവശ്യം', 'വ്യക്തമായ സർട്ടിഫിക്കറ്റ്')},
 ['കോളേജിൽ ആവശ്യമായ ലെറ്റർ നൽകുക.', 'ലേണിംഗ് പ്ലാനും മെന്ററുടെ വിവരങ്ങളും ഉൾപ്പെടുത്തുക.'],
 'കോളേജിൽ കൊടുക്കാൻ കത്തു വേണം,\nസർട്ടിഫിക്കറ്റും ലെറ്ററും\nഒപ്പമുണ്ടാകണം.', topics.CTAS['intern'][0], mentor='B', series='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ', ep=11, next='ഇന്റേൺ ഐപിയും രഹസ്യസ്വഭാവവും', scene='office', theme='faq',
 cap_ml='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ, എപ്പിസോഡ് 11: കോളേജിൽ കൊടുക്കേണ്ട ഇന്റേൺഷിപ്പ് രേഖകളെക്കുറിച്ച് അറിയാം. സർട്ടിഫിക്കറ്റിനൊപ്പം ലെറ്റർ ആവശ്യമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Lakshmiyude Internukal, episode 11: Learn about college internship requirements and letters. Drop your questions in comments. Follow for the next episode.',
 cap_mg='Lakshmiyude Internukal, episode 11: College internship letter details. Comment your doubts below. Follow for more.')

toon('ixx12', 'intern_ip', 'B', {'A': 'ലക്ഷ്മി', 'B': 'അമ്മൂമ്മ', 'C': 'അനു'}, 'ഇന്റേൺ ഉണ്ടാക്കിയ ഡിസൈൻ,\nകമ്പനിയുടെ ഐപി\nആണോ?', [('A', 'അമ്മൂമ്മേ, ഇന്റേൺ ചെയ്ത വർക്കിന്റെ ഐപി ആരുടേതാണ്?'), ('B', 'അനു, ഇന്റേൺഷിപ്പ് കരാറിൽ ഐപിയും കോൺഫിഡൻഷ്യൽ കാര്യങ്ങളും കൃത്യമായി എഴുതണം.'), ('A', 'അത് കമ്പനിക്ക് തന്നെ കിട്ടുമോ?'), ('B', 'ഉറപ്പായും, വർക്കിന്റെ ഉടമസ്ഥതയും രഹസ്യസ്വഭാവവും കരാറിൽ വ്യവസ്ഥ ചെയ്യണം.')],
 {'title': 'ഐപിയും കരാറും', 'rows': [('ഉടമസ്ഥത', 'കമ്പനി ഐപി'), ('വ്യവസ്ഥ', 'കോൺഫിഡൻഷ്യൽ'), ('ഉറപ്പ്', 'കൃത്യമായ കരാർ')], 'total': ('കാര്യം', 'ഐപി സുരക്ഷിതം')},
 ['ഇന്റേൺഷിപ്പ് കരാറിൽ ഐപി വ്യവസ്ഥകൾ ചേർക്കുക.', 'രഹസ്യസ്വഭാവം കൃത്യമായി പാലിക്കുക.'],
 'ഇന്റേൺ ചെയ്ത വർക്കിന്റെ ഐപി,\nകരാറിലൂടെ കമ്പനിയുടെതാവണം.', topics.CTAS['intern'][1], mentor='B', series='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ', ep=12, next='ഇന്റേൺസും പോഷ് നിയമവും', scene='office', theme='faq',
 cap_ml='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ, എപ്പിസോഡ് 12: ഇന്റേണുകളുടെ ഐപിയും കോൺഫിഡൻഷ്യൽ കാര്യങ്ങളും കരാറിൽ എങ്ങനെ ഉൾപ്പെടുത്താമെന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Lakshmiyude Internukal, episode 12: Managing intern IP and confidentiality through agreements. Comment your questions. Follow for the next episode.',
 cap_mg='Lakshmiyude Internukal, episode 12: Intern IP and agreements. Comment your doubts. Follow for more.')
