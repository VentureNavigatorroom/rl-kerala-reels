# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld193', 'dev_contract', 'A', 'office', 'സോഫ്റ്റ്\u200cവെയർ പണിഞ്ഞ് നൽകിയാൽ\nസോഴ്സ് കോഡ് ആരുടെ?', [('A', 'wide', 'രാഹുലേ, സോഫ്റ്റ്\u200cവെയർ ഡെവലപ്പ്മെന്റ് കരാറിൽ ഈ കാര്യം പറയാറുണ്ട്.'), ('V', 'V', 'നേഹ, പണം നൽകിയാൽ കോഡ് ആരുടെ കയ്യിൽ ഇരിക്കണം?'), ('A', 'A', 'പണം മുഴുവൻ നൽകിയ ശേഷവും കോഡ് കമ്പനിക്ക് കൈമാറണം.'), ('V', 'wide', 'അത് കരാറിൽ കൃത്യമായി എഴുതി ചേർക്കണം.')],
 'സോഴ്സ് കോഡ് കൈമാറാത്തത്\nവലിയ പ്രശ്നമാകും.', topics.CTAS['clause'][0], theme='crm',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ വികസിപ്പിച്ചെടുക്കുമ്പോൾ സോഴ്സ് കോഡ് ആരുടെ കയ്യിൽ ആയിരിക്കണം എന്ന് കരാറിൽ വ്യക്തമായിരിക്കണം. പണം നൽകിക്കഴിഞ്ഞാൽ കോഡ് കമ്പനിക്ക് കൈമാറുന്നത് ഉറപ്പാക്കുക.',
 cap_en='When building software, make sure the software contract clearly states that the source code and IP are assigned to your company upon payment.',
 cap_mg='Software contractil source code aarde kayil aanennu clear aayi ezhuthanam. Panam nalkikazhinjal code companyku transfer cheyyuka.')

duo('cld199', 'about_to_sign', 'B', 'metro', 'ഡിജിറ്റൽ കരാറുകൾക്ക്\nആധാർ ഇ-സൈൻ മതിയോ?', [('A', 'wide', 'കിരണേ, ഇലക്ട്രോണിക് കരാറുകൾ ഇന്ന് വ്യാപകമാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഇവയ്ക്ക് നിയമപരമായ അംഗീകാരം ഉണ്ടോ?'), ('A', 'A', 'ഐടി നിയമപ്രകാരം ഇവ പൂർണ്ണമായും സാധുവാണ്.'), ('V', 'wide', 'ചില പ്രത്യേക രേഖകൾ ഒഴികെ എല്ലാം ഒപ്പിടാം.')],
 'ഡിജിറ്റൽ ഒപ്പുകൾ ബിസിനസ്സ്\nവേഗത്തിലാക്കുന്നു.', topics.CTAS['clause'][0], theme='new',
 cap_ml='ഇലക്ട്രോണിക് കരാറുകളും ആധാർ ഇ-സൈനും നിയമപരമായി സാധുവാണ്. ഇത് ബിസിനസ്സ് നടപടികൾ വളരെ വേഗത്തിലാക്കാൻ സഹായിക്കുന്നു.',
 cap_en='Electronic contracts and Aadhaar eSign are legally valid under the IT Act for most business transactions.',
 cap_mg='Electronic agreementsum Aadhaar eSignum legal valid aanu, business speed cheyyunnu.')

desk('clk022', 'dev_contract', 'A', 'സോഫ്റ്റ്\u200cവെയർ കോഡ് ആരുടെ?\nകരാറിൽ ഇത് എഴുതിയില്ലേ?', [('W', 'wide', 'ആപ്പ് പണിഞ്ഞ് കൊടുത്തു,\nസോഴ്സ് കോഡ് ആരുടെ കൈയിലാണ്?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പണം നൽകിയാൽ\nഅവൻ അത് കൈമാറണം.'), ('W', 'close', 'കരാറിൽ കോഡിന്റെ അവകാശത്തെ\nക്കുറിച്ച് പറഞ്ഞിട്ടില്ലെങ്കിലോ?'), ('K', 'wide', 'പണം പൂർണ്ണമായി നൽകുമ്പോൾ സോഴ്സ്\nകോഡ് കമ്പനിക്ക് നൽകണം.'), ('K', 'panel:tick', 'ഗോവിന്ദൻ കൃത്യമായി അത്\nകരാറിൽ ഉൾപ്പെടുത്തിയിരുന്നു.'), ('W', 'think:idea', 'വലിയ തുക മുടക്കുമ്പോൾ ഈ\nകാര്യം ശ്രദ്ധിക്കേണ്ടതല്ലേ?'), ('K', 'panel:shield', 'ഡെലിവറബിളുകളും അക്സെപ്റ്റൻസ്\nമാനദണ്ഡങ്ങളും കൃത്യമായി എഴുതുക.'), ('K', 'panel:scale', 'വ്യക്തമായ സ്കോപ്പ് ഇല്ലാത്ത കരാർ\nവലിയ പ്രശ്നങ്ങൾക്ക് വഴിവെക്കും.'), ('W', 'gag:papers', 'ഇത് മുൻകൂട്ടി അറിഞ്ഞില്ലെങ്കിൽ\nബിസിനസ് തകിടം മറിയും!'), ('K', 'wide', 'കരാറിലെ ഓരോ വാക്കും നമ്മെ\nബാധിക്കുന്നതാണ്.'), ('W', 'close', 'ഇനി ഇത്തരം അബദ്ധങ്ങൾ\nപറ്റില്ല.')],
 'സോഴ്സ് കോഡ് അവകാശം\nകരാറിൽ എഴുതുക', topics.CTAS['clause'][1], example='ഗോവിന്ദൻ', theme='faq', opener='laptop',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ അല്ലെങ്കിൽ ആപ്പ് നിർമ്മിച്ചു നൽകുമ്പോൾ സോഴ്സ് കോഡ് ആരുടെ കൈവശമായിരിക്കണം? കരാറിലെ പ്രധാന നിബന്ധനകൾ അറിയുക.',
 cap_en='Who owns the source code when building software or an app? Know the key agreement clauses to protect your business.',
 cap_mg='സോഫ്റ്റ്\u200cവെയർ അല്ലെങ്കിൽ ആപ്പ് നിർമ്മിച്ചു നൽകുമ്പോൾ സോഴ്സ് കോഡ് ആരുടെ കൈവശമായിരിക്കണം? കരാറിലെ പ്രധാന നിബന്ധനകൾ അറിയുക.')

