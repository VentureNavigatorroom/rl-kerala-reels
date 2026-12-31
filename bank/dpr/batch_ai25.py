# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd303', 'pmegp_dpr', 'B', 'library', 'PMEGP അപേക്ഷകൾ തൽക്കാലം ബാങ്ക്\nസ്വീകരിക്കുന്നുണ്ടോ?', [('A', 'wide', 'അനൂപേ, പുതിയ അപേക്ഷകൾ ഇപ്പോൾ നൽകാൻ പറ്റില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ പദ്ധതി നിലവിലുണ്ട്.'), ('A', 'A', 'റിപ്പോർട്ട് തയ്യാറാക്കി ബാങ്കിൽ സംസാരിക്കാം.'), ('V', 'wide', 'മുദ്ര ലോണിന്റെ സാധ്യതകളും നോക്കാം.')],
 'തയ്യാറെടുപ്പുകൾ\nമുൻകൂട്ടി ചെയ്യാം', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP പദ്ധതിയുടെ പുതിയ അപേക്ഷകൾ തൽക്കാലം എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='Know the current status of fresh PMEGP applications.',
 cap_mg='PMEGP projectinte puthiya abekshakal thalkkaalam enganeyennu ariyam.')

duo('dpd307', 'term_loan', 'B', 'classroom', 'പ്രൊജക്ട് റിപ്പോർട്ടിൽ വരുമാന\nകണക്കുകൾ തെറ്റിയാൽ?', [('A', 'wide', 'ആദർശേ, വരുമാനം കൂട്ടി എഴുതിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'നിമ്മീ, ബാങ്ക് അധിക ചോദ്യങ്ങൾ ചോദിക്കും.'), ('A', 'A', 'കണക്കുകൾ യാഥാർത്ഥ്യത്തോട് അടുത്താകണം.'), ('V', 'wide', 'എല്ലാ രേഖകളിലെയും വിവരങ്ങൾ ഒത്തുപോകണം.')],
 'യഥാർത്ഥ കണക്കുകൾ\nമാത്രം നൽകുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിലെ കണക്കുകൾ തയ്യാറാക്കുമ്പോൾ വരുത്തുന്ന സാധാരണ തെറ്റുകൾ.',
 cap_en='Common mistakes to avoid while preparing numbers in a project report.',
 cap_mg='Project reportile kanakkuukal thayaaraakkumbol varuthunna sadhaarana thettukal.')
