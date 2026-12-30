# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kct138', 'freelance_service', 'A', 'hospital', '3 കാര്യം: ഫ്രീലാൻസ് കരാറുകളിൽ\nഒഴിവാക്കരുതാത്ത പ്രധാന ഘടകങ്ങൾ', [('A', 'wide', 'ജോസഫേ, ഫ്രീലാൻസ് വർക്ക് ചെയ്യുമ്പോൾ കരാർ അത്യാവശ്യമാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ജോലിയുടെ വ്യാപ്തിയും പണവും കൃത്യമായി എഴുതണം.'), ('A', 'A', 'ഡെഡ്\u200cലൈനും പേയ്മെന്റ് രീതിയും മുൻകൂട്ടി പറയുക.'), ('V', 'wide', 'നല്ലൊരു കരാർ ഭാവിയിലെ തർക്കങ്ങൾ തടയും.')],
 'കരാർ എഴുതുമ്പോൾ\nശ്രദ്ധയോടെ ചെയ്യുക', topics.CTAS['contract'][1], theme='tip',
 cap_ml='ഫ്രീലാൻസ് കരാറുകൾ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് കാണാം.',
 cap_en='Three key things to include in every freelance service agreement.',
 cap_mg='Freelance contracts ezhuthumbol sraddhikkenda moonu karyangal.')

duo('kcd139', 'client_deal', 'A', 'office', 'ബിസിനസ് കരാറുകളിൽ പ്രധാനമായി\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ\nഎന്തൊക്കെയാണ്?', [('A', 'wide', 'രാഹുലേ, കരാർ ഒപ്പിടും മുൻപ് എന്തൊക്കെ പരിശോധിക്കണം?'), ('V', 'V', 'നേഹ, പാർട്ടികളും ജോലിയുടെ വ്യാപ്തിയും വ്യക്തമായിരിക്കണം.'), ('A', 'A', 'പേയ്മെന്റ് നിബന്ധനകൾ കൃത്യമായി എഴുതി ചേർക്കുക.'), ('V', 'wide', 'ഇത് ബിസിനസ് സുരക്ഷിതമാക്കാൻ സഹായിക്കും.')],
 'ഉറപ്പുള്ള കരാർ\nബിസിനസിന് കരുത്ത്', topics.CTAS['contract'][1], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ. കരാറിലെ പ്രധാന കാര്യങ്ങൾ അറിയാൻ.',
 cap_en='Send this reel to your friend who is starting a business so they know about contracts.',
 cap_mg='Puthiya business thudangunna frindinu ee reel anachu kodukku.')

