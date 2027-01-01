# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld149', 'dev_contract', 'B', 'office', 'സോഫ്റ്റ്\u200cവെയർ പണിതെങ്കിലും\nസോഴ്സ് കോഡ് കിട്ടിയില്ലേ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കി കൊടുത്തു, പണവും നൽകി.'), ('V', 'V', 'നേഹ, എന്നാൽ സോഴ്സ് കോഡ് ഇപ്പോഴും അവരുടേത്.'), ('A', 'A', 'പണം പൂർണ്ണമായി നൽകുമ്പോൾ സോഴ്സ് കോഡ് കമ്പനിക്ക് എഴുതി വാങ്ങണം.'), ('V', 'wide', 'അില്ലെങ്കിൽ അടുത്ത അപ്ഡേറ്റിന് വീണ്ടും തുക നൽകേണ്ടി വരും.')],
 'സോഴ്സ് കോഡ് കമ്പനിയുടേത് ആകണം\nപണവും നൽകി കോഡും വാങ്ങി വെക്കൂ', topics.CTAS['clause'][0], theme='crm',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ നിർമ്മിച്ചു നൽകുമ്പോൾ സോഴ്സ് കോഡ് കൈമാറുന്നത് കരാറിൽ വ്യക്തമായി പറയണം. പണം നൽകിയാൽ കോഡ് പൂർണ്ണമായും നിങ്ങളുടെ കമ്പനിയുടേതായിരിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="Always ensure the source code is assigned to your company upon final payment for software development. Don't leave your product locked with the vendor.",
 cap_mg='Software develop cheythu nalkumbol source code companykku ezhuthi vanguka. Pookkalum koode kodukkuka.')

duo('cld153', 'lease_franchise', 'B', 'beach', 'കട പൂട്ടി ഇറങ്ങിയാലും\nവാടക നൽകേണ്ടി വരുമോ?', [('A', 'wide', 'നിഖിലേ, ലോക്ക്-ഇൻ കാലയളവിന് മുൻപ് കട ഒഴിഞ്ഞു.'), ('V', 'V', 'ദിവ്യേ, എന്നാൽ ബാക്കി മാസങ്ങളിലെ വാടകയും ഉടമ ആവശ്യപ്പെടുന്നു.'), ('A', 'A', 'കരാറിലെ ലോക്ക്-ഇൻ വ്യവസ്ഥകൾ കൃത്യമായി വായിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'അപ്രതീക്ഷിതമായി കട പൂട്ടേണ്ടി വന്നാൽ ഇത് വലിയ ബാധ്യതയാകും.')],
 'വാടക കരാറിലെ ലോക്ക്-ഇൻ നോക്കുക\nവ്യവസ്ഥകൾ അറിഞ്ഞു മാത്രം കട\nതുടങ്ങുക', topics.CTAS['clause'][0], theme='crm',
 cap_ml='കടയോ ഓഫീസോ വാടകയ്ക്ക് എടുക്കുമ്പോൾ ലോക്ക്-ഇൻ പിരീഡ് വ്യവസ്ഥകൾ ശ്രദ്ധാപൂർവ്വം വായിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Check lease lock-in clauses carefully before signing rental agreements for your shop or office.',
 cap_mg='Rent agreementsil lock-in period vyavasthakalkku munnthryam nalkuka.')
