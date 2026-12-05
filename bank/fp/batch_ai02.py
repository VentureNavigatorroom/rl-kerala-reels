# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd020', 'grant_application', 'A', 'rooftop', 'ഗ്രാന്റ് പാനലിന് വേണ്ടത് എന്തൊക്കെ?', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് ഫോമിൽ മൂന്ന് വർഷത്തെ കണക്ക് വേണം.'), ('V', 'V', 'ആര്യേ, എഴുതി തയ്യാറാക്കിയ അസംഷൻസും നൽകണം.'), ('A', 'A', 'വരുമാനവും ചെലവും കൃത്യമായി കാണിക്കണം.'), ('V', 'wide', 'വ്യക്തതയുള്ള കണക്കുകൾ അപേക്ഷയെ പിന്തുണയ്ക്കും.')],
 'വ്യക്തതയുള്ള കണക്കുകൾ\nനൽകുക', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഗ്രാന്റ് അപേക്ഷകളിൽ സാമ്പത്തിക പ്രൊജക്ഷനുകൾ നൽകേണ്ടതിന്റെ പ്രാധാന്യം മനസ്സിലാക്കുക.',
 cap_en='Know how grant panels evaluate your financial projections and assumptions.',
 cap_mg='Grant applicationil financial projections evide ellam thediyennu manassilakkuka.')

duo('fpd021', 'early_revenue', 'B', 'metro', 'ആദ്യ വരുമാനം വന്നു, ഇനി അടുത്തത്?', [('A', 'wide', 'കിരണേ, വരുമാനവും വളർച്ചയും കണക്കിൽ കൂട്ടണം.'), ('V', 'V', 'അഞ്ജലീ, ബ്രേക്ക് ഈവൻ എപ്പോൾ എത്തും?'), ('A', 'A', 'ക്യാഷ് ഫ്ലോ കൃത്യമായി നിരീക്ഷിക്കണം.'), ('V', 'wide', 'കണക്കുകൾ ഭാവി വളർച്ചയ്ക്ക് അടിത്തറയാണ്.')],
 'ക്യാഷ് ഫ്ലോ\nനിരീക്ഷിക്കുക', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ആദ്യകാല വരുമാനത്തിന് ശേഷം സാമ്പത്തിക പ്രൊജക്ഷനുകൾ എങ്ങനെ അപ്ഡേറ്റ് ചെയ്യാം.',
 cap_en='How to update your financial projections once early revenue starts coming in.',
 cap_mg='Early revenue vannu kazhinjal projections eppadi update cheyyanam.')

duo('fpt024', 'bank_loan', 'B', 'home', '3 കാര്യം: ലോൺ പ്രൊജക്ഷനിൽ ശ്രദ്ധിക്കുക', [('A', 'wide', 'അരുണേ, ആദ്യ വർഷം മാസം തോറും വരുമാനം എഴുതുക.'), ('V', 'V', 'സ്നേഹേ, പി ആൻഡ് എൽ ഉം ക്യാഷ് ഫ്ലോയും ചേർക്കുക.'), ('A', 'A', 'ബ്രേക്ക് ഈവൻ പോയിന്റ് വ്യക്തമാക്കുക.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ ബാങ്കിന് നൽകുക.')],
 'കൃത്യമായ കണക്കുകൾ\nനൽകുക', topics.CTAS['fp'][1], theme='tip',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട കാര്യങ്ങൾ.',
 cap_en='Three key things to keep in mind when preparing financial projections for bank loans.',
 cap_mg='Bank loaninu projections thayarakkumbol sradhikkenda 3 karyangal.')

