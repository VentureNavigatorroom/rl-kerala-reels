# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd050', 'first_b2b_client', 'B', 'office', 'ആദ്യ B2B ഓർഡർ കിട്ടി,\nപക്ഷേ എവിടെയാണ് കരാർ?', [('A', 'wide', 'രാഹുലേ, വലിയ കടക്കാർക്ക് സാധനം അയച്ചു കൊടുക്കാൻ പറഞ്ഞു.'), ('V', 'V', 'നേഹ, ഫോണിൽ പറഞ്ഞതല്ലേ, പിന്നെ എന്തിനാ വേറെ എഴുത്ത്?'), ('A', 'A', 'വാട്ട്സ്ആപ്പ് സന്ദേശങ്ങൾ മാത്രം കോടതിയിൽ തെളിവാകില്ല.'), ('V', 'wide', 'ഓർഡർ തുക ഉറപ്പാക്കാൻ കൃത്യമായ രേഖകൾ വേണം.')],
 'വാക്കുകൾ മാറും,\nകരാർ നിലനിൽക്കും.', topics.CTAS['b2b'][1], theme='crm',
 cap_ml='ബിസിനസ് ഡീലുകൾ നടത്തുമ്പോൾ വാക്കാൽ പറയുന്ന കാര്യങ്ങൾക്ക് നിയമപരമായ സുരക്ഷിതത്വം ഉണ്ടാകണമെന്നില്ല. കൃത്യമായ നിബന്ധനകളോടെയുള്ള രേഖകൾ തയ്യാറാക്കുക. നിങ്ങളുടെ ബിസിനസ് പങ്കാളിത്തങ്ങളെക്കുറിച്ച് കൂടുതൽ അറിയാൻ എംഒ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Verbal business agreements often lack legal protection when disputes arise. Always document terms properly. Comment MOU to know more about safe B2B practices for your business.',
 cap_mg='B2B deals cheyyumpol vakal parayunna karyangalku niyama surakshithathwam undakilla. Krithya nibandhanakalode rekha thayarakkuka. Comment MOU for more details.')

duo('bzd053', 'distributor_deal', 'B', 'metro', 'കേരളം മുഴുവൻ ഡിസ്ട്രിബ്യൂഷൻ വേണോ,\nഈ അഞ്ച് കാര്യം ശ്രദ്ധിക്കൂ!', [('A', 'wide', 'കിരണേ, പുതിയൊരു കമ്പനി അവരുടെ ഉൽപ്പന്നങ്ങൾ വിൽക്കാൻ തന്നു.'), ('V', 'V', 'അഞ്ജലീ, എക്സ്ക്ലൂസീവ് അവകാശം വേണമെങ്കിൽ എന്ത് ചെയ്യണം?'), ('A', 'A', 'കാലാവധിയും പ്രദേശവും കൃത്യമായി കരാറിൽ പറയണം.'), ('V', 'wide', 'അല്ലാതായാൽ പിന്നീട് വലിയ പ്രശ്നങ്ങൾ ഉണ്ടായേക്കാം.')],
 'കരാർ വ്യക്തമായാൽ,\nവ്യാപാരം എളുപ്പമാകും.', topics.CTAS['b2b'][0], theme='crm',
 cap_ml='ഡിസ്ട്രിബ്യൂഷൻ കരാറുകളിൽ എക്സ്ക്ലൂസീവ് അവകാശങ്ങളും സമയപരിധിയും വ്യക്തമായി എഴുതി ചേർക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് ഡീൽ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Specify exclusive rights and time limits clearly in distribution contracts. Comment DEAL for details.',
 cap_mg='Distribution kararukalil exclusive avakashangalum samayaparidhiyum vyaktamayi ezhuthi cherkkuka. Comment DEAL.')

duo('bzt056', 'first_b2b_client', 'B', 'home', '3 കാര്യം:\nബിസിനസ് കരാറിൽ ഒഴിവാക്കാനാവാത്തവ!', [('A', 'wide', 'അരുണേ, പുതിയ കരാർ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, തുക നൽകേണ്ട തീയതിയും ജോലിയുടെ സ്വഭാവവും എഴുതണം.'), ('A', 'A', 'തർക്കങ്ങൾ ഉണ്ടായാൽ എവിടെ പരിഹരിക്കണമെന്ന് വ്യക്തമാക്കണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ കൃത്യമായാൽ നിയമപ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'ശരിയായ കരാർ,\nസുരക്ഷിത ബിസിനസ്.', topics.CTAS['b2b'][1], theme='tip',
 cap_ml='ബിസിനസ് കരാറുകൾ തയ്യാറാക്കുമ്പോൾ ജോലിയുടെ സ്വഭാവം, പേയ്മെന്റ് രീതി, തർക്ക പരിഹാരം എന്നിവ കൃത്യമായി ഉൾപ്പെടുത്തുക. നിങ്ങളുടെ സംശയങ്ങൾക്ക് എംഒ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Include job scope, payment terms, and dispute resolution clauses clearly in business agreements. Comment MOU for assistance.',
 cap_mg='Business kararukal thayarakkumpol joliyude swabhavam, payment reethi enniva vyaktamayi ഉൾപ്പെടുത്തുക. Comment MOU.')

