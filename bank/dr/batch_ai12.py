# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd094', 'raising_first', 'A', 'rooftop', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂമിലെ\nആദ്യം വെക്കേണ്ട ഫയൽ ഏത്?', [('A', 'wide', 'ശ്യാമേ, ഫണ്ടിംഗിന് ചോദിച്ചപ്പോൾ ആദ്യത്തെ ഫോൾഡർ ഏതെന്ന് സംശയം.'), ('V', 'V', 'ആര്യേ, ഇൻകോർപ്പറേഷൻ സർട്ടിഫിക്കറ്റ് ആദ്യം വെക്കണോ?'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ രേഖകളും പാനും എംഓഎയും ആണ് ആദ്യം.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ കൃത്യമായ രേഖകൾ വെക്കുക.')],
 'ആദ്യ ഫോൾഡർ\nഇൻകോർപ്പറേഷൻ രേഖകൾ', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂമിൽ ആദ്യം വെക്കേണ്ട രേഖകൾ ഏതൊക്കെയാണ്? ഇൻകോർപ്പറേഷൻ സർട്ടിഫിക്കറ്റ്, എംഓഎ, പാൻ എന്നിവയാണ് ആദ്യം വേണ്ടത്. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='What goes first in a startup funding data room? Incorporation documents, MOA, and PAN come first. Comment your thoughts below.',
 cap_mg='First funding data roomil muthalil vekkenda documents ethennu nokku. Incorporation documents, MOA, PAN muthalil vekkuka. Comment your feedback.')

duo('drd096', 'messy_docs', 'A', 'gym', 'ഡാറ്റ റൂമിലെ രേഖകൾ ചിതറി\nകിടന്നാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'ജസ്റ്റിനേ, ഇൻവെസ്റ്റർ പരിശോധിച്ചപ്പോൾ പല രേഖകളും കാണാനില്ല.'), ('V', 'V', 'റിയാ, പെൻഡിംഗ് ആയുള്ള ഫയലുകൾ പ്രശ്നമാകുമോ?'), ('A', 'A', 'രേഖകൾ കൃത്യമല്ലാതിരുന്നാൽ ഡ്യൂ ഡിലീജൻസ് വൈകും.'), ('V', 'wide', 'തുടക്കത്തിലെ റെഡ് ഫ്ലാഗുകൾ ഒഴിവാക്കുക.')],
 'വ്യക്തമായ രേഖകൾ\nവേഗത്തിലുള്ള ഡ്യൂ ഡിലീജൻസ്', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ഡാറ്റ റൂമിലെ രേഖകൾ ചിതറിക്കിടന്നാൽ ഡ്യൂ ഡിലീജൻസ് എങ്ങനെ വൈകുമെന്ന് അറിയുക. റെഡ് ഫ്ലാഗുകൾ ഒഴിവാക്കാൻ രേഖകൾ കൃത്യമാക്കുക. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What happens when your data room documents are messy? Learn how pending files delay due diligence. Comment your questions below.',
 cap_mg='Data roomil documents chitharikidannal due diligence epadi delay akum. Red flags ozhivakkan documents sariyakkuka. Comment your doubts.')

