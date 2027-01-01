# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd197', 'key_hire', 'B', 'library', 'പ്രധാന ജോലിക്കാരന് ESOP നൽകാൻ\nആലോചിക്കുന്നുണ്ടോ?', [('A', 'wide', 'അനൂപേ, കമ്പനി ഷെയർ വാങ്ങാൻ ഓപ്ഷൻ കൊടുക്കാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ ഇത് സാധാരണ ഷെയർ അല്ലല്ലോ.'), ('A', 'A', 'കമ്പനി നിയമപ്രകാരം പ്രത്യേക അനുമതി വേണം.'), ('V', 'wide', 'പദ്ധതി കൃത്യമായി രേഖപ്പെടുത്തി വെക്കുക.')],
 'കൃത്യമായ രേഖകൾ\nഎല്ലാത്തിനും വേണം', topics.CTAS['esop'][1], theme='crm',
 cap_ml='പ്രധാന ജോലിക്കാർക്ക് ഓപ്ഷൻ നൽകുമ്പോൾ പാലിക്കേണ്ട നിയമങ്ങൾ എന്തൊക്കെയാണ്? ഈ വീഡിയോ ഉപകാരപ്രദമെങ്കിൽ പങ്കുവെക്കൂ.',
 cap_en='Planning to give ESOP to a key hire? Know the rules. Send this video to someone who needs it.',
 cap_mg='Key hire-nu ESOP kodukkunnundo? Rules ariyu. Send this video to a friend.')

duo('est198', 'esop_employee', 'B', 'rooftop', '3 കാര്യം: ESOP ഓഫർ\nസ്വീകരിക്കും മുൻപ് അറിയേണ്ടത്.', [('A', 'wide', 'ശ്യാമേ, ഓഫർ ലെറ്ററിൽ ഓപ്ഷൻ കണ്ടു സന്തോഷിച്ചോ?'), ('V', 'V', 'ആര്യേ, ഇത് ഉടൻ തന്നെ ഷെയർ ആയി മാറില്ല.'), ('A', 'A', 'ഒരു വർഷമെങ്കിലും കാത്തിരിക്കേണ്ടി വരും.'), ('V', 'wide', 'നിബന്ധനകൾ പൂർണ്ണമായി വായിച്ചു മനസ്സിലാക്കുക.')],
 'വ്യവസ്ഥകൾ നോക്കി\nമാത്രം ഒപ്പിടുക', topics.CTAS['esop'][0], theme='tip',
 cap_ml='ഓഫർ ലെറ്ററിൽ ESOP കാണുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to check before accepting an ESOP offer. Comment your questions below.',
 cap_mg='3 things to check in ESOP offer. Comment your doubts below.')

duo('esd199', 'investor_pool', 'A', 'home', 'നിക്ഷേപകർ നിങ്ങളുടെ കമ്പനിയിൽ\nആദ്യം നോക്കുന്നത് എന്താണ്?', [('A', 'wide', 'അരുണേ, ഫണ്ടിംഗിനായി നോക്കുമ്പോൾ കണക്കുകൾ പ്രധാനമാണ്.'), ('V', 'V', 'സ്നേഹേ, ഓപ്ഷൻ പൂൾ എങ്ങനെ ബാധിക്കും?'), ('A', 'A', 'ഇത് കമ്പനിയുടെ ഓഹരി ഘടനയെ മാറ്റും.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ഇത് പ്ലാൻ ചെയ്യുക.')],
 'ഓഹരി ഘടന\nകൃത്യമായി സൂക്ഷിക്കുക', topics.CTAS['esop'][1], theme='new',
 cap_ml='നിക്ഷേപകർ കമ്പനി പരിശോധിക്കുമ്പോൾ ശ്രദ്ധിക്കുന്ന പ്രധാന കാര്യം എന്താണ്? അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What do investors check first in your cap table? Comment your thoughts below.',
 cap_mg='Investors cap table-il entാണ് നോക്കുന്നത്? Comment your thoughts below.')

duo('esd201', 'key_hire', 'A', 'hospital', 'വാട്സാപ്പിൽ പറഞ്ഞ ഓഫർ\nവെച്ച് ജോലിക്ക് നിൽക്കാമോ?', [('A', 'wide', 'ജോസഫേ, വാക്ക് മാത്രം പോരാ, രേഖകൾ വേണം.'), ('V', 'V', 'ലക്ഷ്മീ, ഔദ്യോഗികമായി സ്കീം തയ്യാറാക്കണം.'), ('A', 'A', 'ബോർഡിന്റെ അനുമതിയും ഇതിന് ആവശ്യമാണ്.'), ('V', 'wide', 'എല്ലാ കാര്യങ്ങളും എഴുതി തയ്യാറാക്കുക.')],
 'വാക്കുകൾ അല്ല\nരേഖകളാണ് പ്രധാനം', topics.CTAS['esop'][1], theme='crm',
 cap_ml='വാട്സാപ്പിൽ പറയുന്ന വാഗ്ദാനങ്ങൾക്ക് നിയമപരമായ വിലയുണ്ടോ? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Is a WhatsApp promise enough for an ESOP? Send this to a friend who needs to know.',
 cap_mg='WhatsApp promise pothumo? Send this to your friend starting a startup.')
