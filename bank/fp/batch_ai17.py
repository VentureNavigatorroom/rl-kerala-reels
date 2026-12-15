# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd077', 'investor_pitch', 'B', 'office', 'ബാങ്ക് ലോണിന് വെച്ച പ്രൊജക്ഷൻ കണ്ടു', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് മാനേജർ പ്രൊജക്ഷൻ പേപ്പർ തടഞ്ഞു.'), ('V', 'V', 'നേഹ, എന്താ പ്രശ്നം, കണക്കുകൾ ശരിയല്ലേ?'), ('A', 'A', 'ആദ്യത്തെ ഒരു വർഷം മാസം തോറും വേണം.'), ('V', 'wide', 'കണക്ക് കൃത്യമായാൽ ആശങ്ക തീർന്നു.')],
 'കൃത്യമായ കണക്കുകൾ\nബാങ്ക് ലോണിന് വേണം', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിനും ഗ്രാന്റിനും പ്രൊജക്ഷൻ തയാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important things to check when preparing projections for bank loans and grants. Send this to your friends.',
 cap_mg='Bank loan-num grant-um projection thayarakkumbol sredhikkenda karyangal. Idhu ningalude friends-nnu ayachu kodukku.')

duo('fpd080', 'pre_revenue', 'A', 'home', 'ഇൻവെസ്റ്റർ ചോദിച്ച കണക്കുകൾ ഇതാണ്', [('A', 'wide', 'അരുണേ, ഇൻവെസ്റ്റർക്ക് നൽകിയ ഷീറ്റ് തള്ളി.'), ('V', 'V', 'സ്നേഹേ, എവിടെയാണ് കണക്കുകളിൽ തെറ്റ് വന്നത്?'), ('A', 'A', 'വളർച്ചയുടെ വേഗത അതിശയോക്തിയാണ്.'), ('V', 'wide', 'കണക്കുകൾ യാഥാർത്ഥ്യത്തോട് അടുക്കണം.')],
 'യഥാർത്ഥ ട്രാക്ഷൻ\nവളരെ പ്രധാനമാണ്', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ കണക്കുകൾ അവതരിപ്പിക്കുമ്പോൾ വരുത്തുന്ന സാധാരണ തെറ്റുകൾ എന്തൊക്കെ?',
 cap_en='What are the common mistakes when presenting numbers to investors?',
 cap_mg='Investor-marude munnil kanakukal avatharipikkumbol varuthunna sadharana thettukal enthokke?')
