# clause: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld047', 'dev_contract', 'A', 'office', 'സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കി\nസോഴ്സ് കോഡ് ആർക്ക് സ്വന്തം?', [('A', 'wide', 'രാഹുലേ, ഐടി വെണ്ടർ നിർമിച്ച ആപ്പിന്റെ സോഴ്സ് കോഡ് കമ്പനിക്ക് കിട്ടുമോ?'), ('V', 'V', 'നേഹ, പണം മുഴുവൻ കൊടുത്താൽ കിട്ടില്ലേ?'), ('A', 'A', 'കരാറിൽ IP ഒഴിഞ്ഞു നൽകാൻ വ്യക്തമായി എഴുതിയില്ലെങ്കിൽ വെണ്ടർക്ക് സ്വന്തമായിരിക്കും.'), ('V', 'wide', 'പണം കൊടുത്താൽ മാത്രം പോരാ അവകാശം കരാറിലൂടെ എഴുതി വാങ്ങണം.')],
 'കരാറിലെ IP അവകാശം\nനിങ്ങൾക്ക് എന്താണ് സംശയം?', topics.CTAS['clause'][0], theme='faq',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ വികസിപ്പിക്കുമ്പോൾ IP അവകാശങ്ങൾ കരാറിൽ കൃത്യമായി എഴുതിയിരിക്കണം. ഇല്ലെങ്കിൽ പണം മുഴുവൻ നൽകിയാലും സോഴ്സ് കോഡ് കമ്പനിക്ക് സ്വന്തമാകില്ല. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='When developing software, IP rights must be clearly stated in the contract. Otherwise, even if full payment is made, the source code may not belong to the company. What doubts do you have on this? Comment below.',
 cap_mg='Software undakkumbol IP rights contract-il vyakthamayi ezhuthanam. Illenkil cash koduthalum source code company-kku kittilla. Ningalkku ithil enthane samsayam? Comment cheyyu.')

duo('cld048', 'about_to_sign', 'B', 'metro', 'ജീവനക്കാരൻ ജോലി മാറിയാൽ\nകേസ് കൊടുക്കാമോ?', [('A', 'wide', 'കിരണേ, കമ്പനി വിട്ട ജീവനക്കാരൻ പുതിയ ജോലിക്ക് കയറുന്നത് തടയാൻ കരാർ വെയ്ക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, രണ്ട് വർഷത്തേക്ക് വേറെ എങ്ങും പോകരുത് എന്ന് എഴുതാമല്ലോ?'), ('A', 'A', 'ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 27 പ്രകാരം തൊഴിൽ ചെയ്യാനുള്ള അവകാശം തടയുന്നത് വോയ്ഡ് ആണ്.'), ('V', 'wide', 'ജോലി ചെയ്യുന്ന സമയത്തെ നിയന്ത്രണം ആകാം, കഴിഞ്ഞ ശേഷമുള്ളത് നടപ്പില്ല.')],
 'ജോലി കഴിഞ്ഞുള്ള നിയന്ത്രണം\nനിയമപരമായി നിലനിൽക്കില്ല.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='ജോലി ഒഴിയുന്ന ജീവനക്കാരെ മറ്റ് സ്ഥാപനങ്ങളിൽ ജോലി ചെയ്യുന്നതിൽ നിന്ന് തടയുന്ന കരാർ വ്യവസ്ഥകൾ നിയമപരമായി നിലനിൽക്കില്ല. സെക്ഷൻ 27 പ്രകാരം തൊഴിൽ ചെയ്യാനുള്ള അവകാശം തടയാനാവില്ല. സ്ഥാപനത്തിന്റെ രഹസ്യവിവരങ്ങൾ സംരക്ഷിക്കാൻ കോൺഫിഡൻഷ്യാലിറ്റി വ്യവസ്ഥകൾ ഉപയോഗിക്കാം.',
 cap_en='Post-termination non-compete clauses restraining someone from lawful trade are void under Section 27 of the Indian Contract Act. Restraints during employment are generally acceptable.',
 cap_mg='Joli kazhinja shesham mattu sthapanathil joli cheyyunnath thadayunna clause legal-ayi nilanilkilla. Section 27 prakaram ithu void aanu.')

desk('clk007', 'dev_contract', 'A', 'കരാറിൽ സോഴ്സ് കോഡ് എഴുതിയില്ലേ?\nഅത് വലിയ വിനയാകും!', [('W', 'wide', 'കമ്പനിയുടെ സോഫ്റ്റ്\u200cവെയർ ഡെവലപ്\u200cമെന്റ് കരാറിൽ സോഴ്സ് കോഡ് വച്ചില്ലെങ്കിൽ പണി പാളുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പണം മുഴുവൻ കൊടുത്താലും കോഡ് നിനക്ക് കിട്ടില്ല!'), ('W', 'close', 'അതെന്താ അങ്ങനെ? നമ്മൾ പണം കൊടുത്തതല്ലേ?'), ('K', 'panel:laptop', 'സിദ്ദിഖ് ആപ്പ് പണിയിച്ചു. പണം മുഴുവൻ നൽകി.'), ('K', 'panel:rejected', 'പക്ഷേ കരാറിൽ ബുദ്ധിപരമായ സ്വത്ത് മാറ്റിയെഴുതിയില്ല. ഒടുവിൽ വെണ്ടർ കൊണ്ടുപോയി!'), ('W', 'wide', 'അപ്പോൾ പണം കൊടുത്താലും കോഡിന്റെ അവകാശം നമുക്ക് കിട്ടില്ലേ?'), ('K', 'panel:signature', 'പണം പൂർണ്ണമായി നൽകിയാൽ ബുദ്ധിപരമായ സ്വത്തും സോഴ്സ് കോഡും കമ്പനിക്ക് കൈമാറണം എന്ന് എഴുതണം.'), ('K', 'panel:approved', 'ഇത് കരാറിൽ വ്യക്തമായി ചേർത്താൽ മാത്രമേ അവകാശം പൂർണ്ണമായും നിനക്ക് കിട്ടൂ.'), ('W', 'gag:shake', 'അയ്യോ! ഇത് ഞാൻ നേരത്തെ അറിഞ്ഞില്ലല്ലോ!'), ('K', 'react:laugh', 'കരാറിൽ ഒപ്പിടും മുൻപ് ഈ വരികൾ ശ്രദ്ധിക്കൂ.')],
 'കരാറുകൾ കൃത്യമായി വായിക്കാം\nഅവകാശങ്ങൾ സംരക്ഷിക്കാം', topics.CTAS['clause'][1], example='സിദ്ദിഖ്', theme='faq', opener='docs',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ വികസന കരാറുകളിൽ സോഴ്സ് കോഡും ബുദ്ധിപരമായ സ്വത്തവകാശവും കൈമാറുന്ന വ്യവസ്ഥകൾ വ്യക്തമായി എഴുതിയിരിക്കണം. പണം നൽകിയാലും കരാറിൽ ഇല്ലെങ്കിൽ അവകാശം വെണ്ടർക്ക് തന്നെയായിരിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Ensure IP and source code assignment clauses are clearly mentioned in your dev contracts before signing.',
 cap_mg="Ensuring source code ownership in software contracts protects your startup's core assets.")

