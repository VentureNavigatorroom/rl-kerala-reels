# ud: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

toon('yx16', 'supplier_unpaid', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സുരേഷ്'}, 'ഒരിക്കൽ ഉദ്യം എടുത്താൽ\nഅത് റീനൂവൽ\nചെയ്യാൻ വേണോ?', [('A', 'അപ്പൂപ്പൻ, ഉദ്യം രജിസ്ട്രേഷൻ ഒരിക്കൽ ചെയ്താൽ, എല്ലാ വർഷവും റീനൂവൽ ചെയ്യാൻ വേണ്ടോ?'), ('B', 'ബിനുവേ, ഉദ്യം രജിസ്ട്രേഷനിൽ റീനൂവൽ ആവശ്യമില്ല. പക്ഷേ നിങ്ങളുടെ വിശദാംശങ്ങൾ അപ്ഡേറ്റ് ചെയ്ത് വയ്ക്കണം.'), ('A', 'അപ്പോൾ ടേൺഓവർ മാറിയാൽ എന്ത് ചെയ്യണം? ഉദാഹരണത്തിന്, സ്മോളാക്കി ചേരാൻ പറ്റുമോ?'), ('B', 'അതെ, നിങ്ങളുടെ വിവരങ്ങൾ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്താൽ, പുതിയ കാറ്റഗറിയിലേക്ക് മാറും. അത് ഓൺലൈനായി തന്നെ ചെയ്യാം.')],
 {'title': 'ഉദ്യം റീനൂവൽ', 'rows': [('റീനൂവൽ', 'ആവശ്യമില്ല'), ('അപ്ഡേറ്റ്', 'വിവരങ്ങൾ കൂടിയാൽ'), ('പോർട്ടൽ', 'ഓൺലൈൻ മാറ്റം')], 'total': ('കുറിപ്പ്', 'വിവരങ്ങൾ നേരത്തേ മാറ്റുക')},
 ['ഉദ്യം രജിസ്ട്രേഷനിൽ റീനൂവൽ ആവശ്യമില്ല.', 'ബിസിനസ് വിവരങ്ങൾ മാറിയാൽ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യണം.'],
 'ഒരിക്കൽ രജിസ്റ്റർ ചെയ്താൽ മതി.\nവിവരങ്ങൾ മാറുമ്പോൾ അപ്ഡേറ്റ്\nചെയ്താൽ പോരാ.', topics.CTAS['ud'][0], mentor='B', series='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്', ep=16, next='അടുത്തത്: CGTMSE ഗ്യാരണ്ടി എന്താണ്? കോളറ്ററൽ ഇല്ലാതെ ലോൺ എങ്ങനെ?', scene='shop', theme='new',
 cap_ml='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്, എപ്പിസോഡ് 16: ഉദ്യം രജിസ്ട്രേഷനിൽ റീനൂവൽ ആവശ്യമില്ല. പക്ഷേ നിങ്ങളുടെ ബിസിനസ് വിവരങ്ങൾ മാറിയാൽ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്ത് വയ്ക്കണം. നിങ്ങളുടെ ഉദ്യം വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്തിട്ടുണ്ടോ? അടുത്ത ഏപിസോഡിൽ CGTMSE ഗ്യാരണ്ടി കഥ. ഫോളോ ചെയ്യൂ.',
 cap_en="Binu's Workshop, episode 16: Udyam registration does not require renewal. However, you must update your business details on the portal if they change. Have you updated your Udyam details recently? Follow for the next episode on CGTMSE guarantees.",
 cap_mg='Binu-vinte Workshop, episode 16: Udyam registration-il renewal avashyamilla. Parayaa ninge business vivarangal mariyal portal-il update cheythu vaikkam. Ninge Udyam vivarangal update cheyyithunde? Next episode ekkum CGTMSE guarantee kathay. Follow cheyyu.')

