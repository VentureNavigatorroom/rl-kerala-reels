# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd352', 'pmegp_dpr', 'B', 'library', 'PMEGP അപേക്ഷ തൽക്കാലം എങ്ങനെയെന്ന്\nഅറിയാമോ?', [('A', 'wide', 'അനൂപേ, പുതിയ അപേക്ഷകൾ ഇപ്പോൾ പോർട്ടലിൽ ലഭ്യമല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ പദ്ധതി നിർത്തിയിട്ടില്ലല്ലോ?'), ('A', 'A', 'അതെ, മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ കാത്തിരിക്കണം.'), ('V', 'wide', 'അതിനിടയിൽ പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക.')],
 'റിപ്പോർട്ട് തയ്യാറാക്കി\nസമയം ലാഭിക്കുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='PMEGP സ്കീമിലെ പുതിയ മാറ്റങ്ങളെക്കുറിച്ച് അറിയുക.',
 cap_en='Current status of PMEGP applications.',
 cap_mg='PMEGP apekshakal thalkalam enganeyennu ariamo.')

duo('dpd354', 'term_loan', 'A', 'classroom', 'പ്രൊജക്ട് റിപ്പോർട്ടിലെ നമ്പറുകൾ\nതെറ്റിയാൽ?', [('A', 'wide', 'ആദർശേ, വിൽപന കണക്കുകൾ പെരുപ്പിച്ചു കാണിച്ചു.'), ('V', 'V', 'നിമ്മീ, ബാങ്ക് മാനേജർ ഇത് ചോദ്യം ചെയ്തു.'), ('A', 'A', 'കണക്കുകൾ തമ്മിൽ പൊരുത്തക്കേടുകൾ ഉണ്ട്.'), ('V', 'wide', 'യഥാർത്ഥ കണക്കുകൾ മാത്രം റിപ്പോർട്ടിൽ നൽകുക.')],
 'യഥാർത്ഥ കണക്കുകൾ\nവിശ്വാസ്യത നൽകും', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിൽ നമ്പറുകൾ നൽകുമ്പോൾ വരുത്തുന്ന തെറ്റുകൾ.',
 cap_en='What happens if numbers in the project report are wrong.',
 cap_mg='Project reportile numberukal thettiyal.')

duo('dpd355', 'mudra_dpr', 'B', 'home', 'ഡി.പി.ആർ തയ്യാറാക്കുമ്പോൾ\nഒഴിവാക്കേണ്ട തെറ്റുകൾ', [('A', 'wide', 'അരുണേ, സ്വന്തം മുതൽമുടക്ക് കണക്കാക്കാൻ മറന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് ലോൺ അംഗീകാരത്തെ ബാധിക്കുമോ?'), ('A', 'A', 'തീർച്ചയായും, മാർജിൻ മണി വ്യക്തമായി കാണിക്കണം.'), ('V', 'wide', 'ബാങ്ക് ചെക്ക് ലിസ്റ്റ് നോക്കി റിപ്പോർട്ട് ഉണ്ടാക്കുക.')],
 'ശരിയായ രീതിയിൽ\nറിപ്പോർട്ട് തയ്യാറാക്കുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ഡി.പി.ആർ തയ്യാറാക്കുമ്പോൾ ഒഴിവാക്കേണ്ട പ്രധാന തെറ്റുകൾ.',
 cap_en='Common mistakes to avoid while preparing a DPR.',
 cap_mg='DPR thayarakkumbol ozhivakkenda thettukal.')

