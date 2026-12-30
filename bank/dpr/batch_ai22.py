# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd289', 'term_loan', 'A', 'office', 'ബാങ്ക് ലോണിന് DPR കൊടുക്കുമ്പോൾ ഉള്ള\nതെറ്റ്', [('A', 'wide', 'രാഹുലേ, പ്രൊജക്ട് റിപ്പോർട്ടിൽ വിൽപ്പനയും ലാഭവും കൂട്ടി എഴുതി.'), ('V', 'V', 'നേഹ, ബാങ്ക് ഇത് കണ്ട് ചോദ്യം ചോദിക്കുമോ?'), ('A', 'A', 'തീർച്ചയായും, കണക്കുകൾ കൃത്യവും യാഥാർത്ഥ്യവുമായിരിക്കണം.'), ('V', 'wide', 'തട്ടിപ്പുകൂട്ടിയ കണക്കുകൾ ബാങ്ക് ഉടൻ തള്ളിക്കളയും.')],
 'യഥാർത്ഥ കണക്കുകൾ മാത്രം\nബാങ്ക് അംഗീകരിക്കും', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രൊജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. വിൽപ്പനയും ലാഭവും മാറ്റി എഴുതിയാൽ എന്ത് സംഭവിക്കും? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Common mistakes while preparing a project report for a bank loan. Why realistic numbers matter for your business.',
 cap_mg='Bank loaninu project report thayarakumbol shradhikenda karyangal.ingane cheithal enthu sambhavikum?')

duo('dpd293', 'working_capital', 'A', 'metro', 'വർക്കിംഗ് ക്യാപിറ്റലിന് CMA ഡാറ്റ\nവേണോ?', [('A', 'wide', 'കിരണേ, വലിയ ലോണുകൾക്ക് ബാങ്ക് CMA ഡാറ്റ ചോദിക്കും.'), ('V', 'V', 'അഞ്ജലീ, ഇത് സാധാരണ റിപ്പോർട്ടിൽ നിന്ന് മാറിയാണോ?'), ('A', 'A', 'അതെ, ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റുകൾ ഇതിൽ വേണം.'), ('V', 'wide', 'ഇത് സാധാരണയായി സിഎ തയ്യാറാക്കുന്നതാണ്.')],
 'CMA ഡാറ്റ കൃത്യമായി\nബാങ്കിൽ നൽകുക', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് എന്തിനാണ് CMA ഡാറ്റ ചോദിക്കുന്നത്? ഇത് എങ്ങനെ ബാങ്കിനെ സഹായിക്കുന്നു?',
 cap_en='Why do banks ask for CMA data for working capital loans? Know the details.',
 cap_mg='Working capital loaninu enthanu CMA data chodikkunnathu? ivide manasilarkkam.')

duo('dpd295', 'expansion', 'B', 'gym', 'ഒരു റിപ്പോർട്ട് പല ആവശ്യങ്ങൾക്ക്\nഉപയോഗിക്കാമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ബാങ്കിനും മറ്റ് സ്കീമുകൾക്കും ഒരേ റിപ്പോർട്ട് മതിയോ?'), ('V', 'V', 'റിയാ, അതെ, അടിസ്ഥാന വിവരങ്ങൾ ഒന്നുതന്നെയാണ്.'), ('A', 'A', 'എന്നാൽ ബാങ്കിന്റെ നിർദ്ദേശങ്ങൾ മാറ്റങ്ങൾ വരുത്താം.'), ('V', 'wide', 'ചെക്ക്ലിസ്റ്റ് നോക്കി മാത്രം സമർപ്പിക്കുക.')],
 'ശരിയായ ചെക്ക്ലിസ്റ്റ്\nഉപയോഗിക്കുക', topics.CTAS['dpr'][1], theme='new',
 cap_ml='തയ്യാറാക്കിയ പ്രൊജക്ട് റിപ്പോർട്ട് മറ്റ് ആവശ്യങ്ങൾക്ക് ഉപയോഗിക്കാൻ പറ്റുമോ? ഈ റീൽ പുതിയ ബിസിനസുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you use the same project report for multiple purposes? Send this to a friend starting a business.',
 cap_mg='Oru project report pala karyangalkku upayogikkamo? Ithu oru friendinu send cheyyu.')
