# contract: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd072', 'staff_contract', 'A', 'office', 'സ്റ്റാഫിന്റെ ജോലി? IP ആര്ക്ക്', [('A', 'wide', 'രാഹുലേ, എന്റെ ഡിസൈനർ തിരിച്ചുപോയപ്പോൾ അവർ ചെയ്ത ലോഗോ ഉപയോഗിക്കാൻ കഴിയില്ലെന്ന് ഉറ്റപ്പോൾ.'), ('V', 'V', 'നേഹ, അത് എന്റെ പണം ഉപയോഗിച്ച് വർക്ക് ചെയ്തതല്ലേ? എന്താണ് നിയമം?'), ('A', 'A', "കരാറിൽ 'IP' ക്ലോസ് ഉണ്ടെങ്കിൽ, ജോലി ചെയ്യുന്നതിനിടെ ഉണ്ടാകുന്ന മാറ്റങ്ങൾ കമ്പനിക്കായിരിക്കും."), ('V', 'wide', 'IP ക്ലോസ് ഇല്ലാത്ത എംപ്ലോയ്മെന്റ് കരാർ ഒരു അപകടമാണ്.')],
 'IP ക്ലോസ്\nഅത്യാവശ്യം', topics.CTAS['contract'][0], theme='new',
 cap_ml='സ്റ്റാഫ് ജോലി ചെയ്തുകിട്ടുന്ന IP (Intellectual Property) ആരാണ് ഉടമ എന്നത് കരാറിൽ വ്യക്തമാക്കണം. IP ക്ലോസ് ഇല്ലാത്ത എംപ്ലോയ്മെന്റ് കരാർ ഒരു അപകടമാണ്. നിങ്ങളുടെ സംശയം എന്താണ്?',
 cap_en='You must clearly state in the contract who owns the IP created by your staff. An employment contract without an IP clause is a risk. What is your doubt?',
 cap_mg='Staff job cheythukittunna IP (Intellectual Property) aaram oru ennum contract-il vyaktham. IP clause illa employment contract oru appaktham. Neengalude sunshayam enthan?')

toon('kcx11', 'client_deal', 'B', {'A': 'ഡെയ്സി', 'B': 'അപ്പൂപ്പൻ', 'C': 'ടോമി'}, 'വർക്കിന്റെ ഉടമസ്ഥത ആർക്ക്?\nകരാറിലെ IP ക്ലോസ്', [('A', 'കരാറിൽ IP ക്ലോസ് എന്തിനാണ് വെക്കുന്നത്?'), ('B', 'ഡെയ്സി, വർക്കിന്റെ ഉടമസ്ഥത ആർക്കാണെന്നും രഹസ്യങ്ങൾ സൂക്ഷിക്കേണ്ടതെങ്ങനെയെന്നും അതിലുണ്ട്.'), ('A', 'ബാധ്യതകളുടെ പരിധിയോ?'), ('B', 'ആരെങ്കിലും നഷ്ടം വരുത്തിയാൽ നഷ്ടപരിഹാരം എങ്ങനെ നൽകണമെന്ന് ലയബിലിറ്റി ലിമിറ്റ്സ് വ്യക്തമാക്കും.')],
 {'title': 'IP ഉം രഹസ്യസ്വഭാവവും', 'rows': [('ഉടമസ്ഥത', 'ആര് സ്വന്തമാക്കുന്നു'), ('രഹസ്യം', 'വിവരങ്ങൾ പുറത്തുവിടരുത്'), ('ബാധ്യത', 'പരിധികൾ നിശ്ചയിക്കുക')], 'total': ('കരാർ', 'ശ്രദ്ധിക്കുക')},
 ['വർക്കിന്റെ ഉടമസ്ഥത ആർക്കാണെന്ന് കരാറിൽ വ്യക്തമാക്കണം.', 'രഹസ്യസ്വഭാവവും ബാധ്യതകളുടെ പരിധികളും കൃത്യമായി എഴുതുക.'],
 'ഉടമസ്ഥതയും രഹസ്യവും\nകൃത്യമാക്കിക്കോളൂ, കരാർ\nഉറപ്പുള്ളതാവട്ടെ.', topics.CTAS['contract'][0], mentor='B', series='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ', ep=11, next='കരാർ അവസാനിപ്പിക്കുന്നതും തർക്കങ്ങൾ തീർക്കുന്നതും എങ്ങനെയെന്ന് നോക്കാം', scene='shop', theme='faq',
 cap_ml='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ, എപ്പിസോഡ് 11: കരാറിലെ IP ക്ലോസും രഹസ്യസ്വഭാവവും എത്രത്തോളം പ്രധാനമാണെന്ന് നോക്കാം. നിയമപരമായ സുരക്ഷയ്ക്ക് ഇത് അത്യാവശ്യമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.\n\nഈ പരമ്പരയിലെ അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടുത്താതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Daisy's studio contract, episode 11: Understanding IP clause and confidentiality in agreements. Follow for more.",
 cap_mg="Daisy's studio contract, episode 11: IP clause and confidentiality. Comment cheyyu, follow cheyyu.")

