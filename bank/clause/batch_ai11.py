# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld074', 'lease_franchise', 'B', 'office', 'കട ഒഴിഞ്ഞിട്ടും ഡെപ്പോസിറ്റ് തിരികെ\nകിട്ടിയില്ലേ?', [('A', 'wide', 'രാഹുലേ, കടയൊഴിഞ്ഞ ഉടൻ ഡെപ്പോസിറ്റ് തിരികെ ചോദിച്ചു.'), ('V', 'V', 'നേഹ, എന്നാൽ ഉടൻ തുക കിട്ടിയില്ല.'), ('A', 'A', 'കരാറിൽ തുക തിരികെ നൽകേണ്ട തീയതി എഴുതണം.'), ('V', 'wide', 'കൃത്യമായ വ്യവസ്ഥകൾ ഇല്ലെങ്കിൽ തുക വൈകാം.')],
 'കരാറിൽ വ്യവസ്ഥകൾ വേണം\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['clause'][0], theme='faq',
 cap_ml='കടയൊഴിയുമ്പോൾ ഡെപ്പോസിറ്റ് തിരികെ കിട്ടാൻ കരാറിൽ വ്യവസ്ഥകൾ വ്യക്തമായി എഴുതണം. വൈകിയാൽ ബുദ്ധിമുട്ടാകും.\nCLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Deposit refund terms must be clear in every lease agreement to avoid delayed payments.',
 cap_mg='Kadayoliyumbol deposit thirike kittan kararil vyavasthakal clear aayi ezhuthanam.')

duo('cld079', 'lease_franchise', 'B', 'home', 'കട ഒഴിഞ്ഞിട്ടും വാടക നൽകേണ്ടി വരുമോ?', [('A', 'wide', 'അരുണേ, ലോക്ക് ഇൻ കാലാവധി തീരും മുമ്പ് ഒഴിയുന്നു.'), ('V', 'V', 'സ്നേഹേ, ബാക്കി മാസത്തെ വാടക നൽകാമോ?'), ('A', 'A', 'കരാറിലെ ലോക്ക് ഇൻ വ്യവസ്ഥ പരിശോധിക്കുക.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ മുഴുവൻ തുകയും നൽകേണ്ടി വരും.')],
 'ലോക്ക് ഇൻ കാലാവധി അറിയുക\nവാടക ബാധ്യത ശ്രദ്ധിക്കുക', topics.CTAS['clause'][0], theme='crm',
 cap_ml='കടയൊഴിയുമ്പോൾ ലോക്ക് ഇൻ കാലാവധിയും വാടക ബാധ്യതയും കരാറിൽ എങ്ങനെയാണെന്ന് നോക്കണം.\nCLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Check lease lock-in periods and rent obligations before exiting a commercial space.',
 cap_mg='Kadayoliyumbol lock in kaalavathiyum vaadaka badhyathayum kararil enganeyannu nokkanam.')
