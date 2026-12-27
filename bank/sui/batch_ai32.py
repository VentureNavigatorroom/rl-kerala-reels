# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud228', 'traditional_innovator', 'B', 'rooftop', 'പത്ത് വർഷം കഴിഞ്ഞ കമ്പനിക്ക് DPIIT\nകിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ സ്ഥാപനം തുടങ്ങിയിട്ട് ഇപ്പോൾ പതിനൊന്ന് വർഷമായി.'), ('V', 'V', 'ആര്യേ, ഇപ്പോൾ DPIIT അംഗീകാരത്തിന് അപേക്ഷിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'പത്ത് വർഷത്തിൽ താഴെ പ്രായമുള്ള കമ്പനികൾക്കേ പറ്റൂ.'), ('V', 'wide', 'ഡീപ് ടെക് ആണെങ്കിൽ ഇരുപത് വർഷം വരെയാകാം.')],
 'പത്ത് വർഷമാണ് പരിധി\nഡീപ് ടെക്കിന് ഇളവുണ്ട്', topics.CTAS['sui'][0], theme='crm',
 cap_ml='പത്ത് വർഷത്തിൽ കൂടുതൽ പഴക്കമുള്ള കമ്പനികൾക്ക് സാധാരണയായി DPIIT അംഗീകാരം കിട്ടില്ല.\nനിങ്ങളുടെ കമ്പനിക്ക് എത്ര വർഷമായി?',
 cap_en='Companies older than ten years generally cannot get DPIIT recognition.\nHow old is your company?',
 cap_mg='Ten yearsil kooduthal pazhakkamulla companiesinu DPIIT recognition kittilla.\nNingalude companykku ethra varshamayi?')

duo('ud230', 'investor_ready', 'B', 'office', 'ടേേൺഓവർ കൂടിയാൽ DPIIT റദ്ദാകുമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കമ്പനിയുടെ വിറ്റുവരവ് ഇത്തവണ വളരെ കൂടി.'), ('V', 'V', 'നേഹ, ഇനി DPIIT അംഗീകാരം റദ്ദാകുമോ?'), ('A', 'A', 'വിറ്റുവരവ് ഇരുനൂറ് കോടി കവിഞ്ഞാൽ പ്രശ്നമാകും.'), ('V', 'wide', 'അത് വരെ ആനുകൂല്യങ്ങൾ തടസ്സമില്ലാതെ കിട്ടും.')],
 'വിറ്റുവരവ് പരിധി പാലിക്കണം\nനിയമങ്ങൾ അറിഞ്ഞിരിക്കുക', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ വിറ്റുവരവ് നിശ്ചിത പരിധി കടന്നാൽ സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തെ ബാധിക്കാം.\nഇത് സംബന്ധിച്ച് എന്താണ് നിങ്ങളുടെ അഭിപ്രായം?',
 cap_en='If your turnover crosses the limit, it affects your startup recognition.\nWhat are your thoughts on this?',
 cap_mg='Turnover limit kaddannal athu startup recognitionu badhikkum.\nIthil ningalude abhiprayam enthanu?')

duo('ud231', 'tech_founder', 'A', 'metro', 'പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിന് DPIIT\nകിട്ടുമോ?', [('A', 'wide', 'കിരണേ, ഞങ്ങൾ രജിസ്റ്റർ ചെയ്ത ഒരു പാർട്ണർഷിപ്പ് സ്ഥാപനമാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് DPIIT അംഗീകാരത്തിന് അപേക്ഷിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത പാർട്ണർഷിപ്പ് ആണെങ്കിൽ അപേക്ഷിക്കാം.'), ('V', 'wide', 'കൂടാതെ എൽ.എൽ.പിക്കും പ്രൈവറ്റ് ലിമിറ്റഡിനും പറ്റും.')],
 'രജിസ്ട്രേഷൻ നിർബന്ധമാണ്\nഎല്ലാവർക്കും അപേക്ഷിക്കാം', topics.CTAS['sui'][1], theme='crm',
 cap_ml='രജിസ്റ്റർ ചെയ്ത പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങൾക്കും സഹകരണ സംഘങ്ങൾക്കും DPIIT അംഗീകാരത്തിന് അപേക്ഷിക്കാം.\nBENEFITS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Registered partnerships and cooperative societies can also apply for DPIIT recognition.\nComment BENEFITS.',
 cap_mg='Registered partnershipsthum cooperative societiesinum DPIIT recognitionu apply cheyyam.\nComment BENEFITS.')

duo('ud232', 'grant_seeker', 'B', 'home', 'സ്റ്റാർട്ടപ്പുകൾക്ക് ലേബർ നിയമങ്ങളിൽ\nഇളവുണ്ടോ?', [('A', 'wide', 'അരുണേ, പുതിയ സ്റ്റാർട്ടപ്പുകൾക്ക് ലേബർ നിയമങ്ങൾ ബാധകമാണോ?'), ('V', 'V', 'സ്നേഹേ, DPIIT കിട്ടിയാൽ സ്വയം സാക്ഷ്യപ്പെടുത്താം.'), ('A', 'A', 'പല ലേബർ നിയമങ്ങളിലും പരിസ്ഥിതി നിയമങ്ങളിലും ഇളവുണ്ട്.'), ('V', 'wide', 'പുതിയ സംരംഭങ്ങൾക്ക് ഇത് വലിയൊരു ആശ്വാസമാണ്.')],
 'സ്വയം സാക്ഷ്യപ്പെടുത്താം\nനിയമങ്ങളിൽ ഇളവുകൾ കിട്ടും', topics.CTAS['sui'][0], theme='new',
 cap_ml='ഡി.പി.ഐ.ഐ.ടി അംഗീകാരം ഉള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് ചില ലേബർ, പരിസ്ഥിതി നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തൽ സൗകര്യമുണ്ട്.\nഈ റീൽ ആ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='DPIIT recognised startups get self-certification benefits under labour and environment laws.\nSend this reel to that friend.',
 cap_mg='DPIIT recognised startupsinu labour, environment lawsil self-certification facility undu.\nEe reel aa friendinu ayachukodukku.')

