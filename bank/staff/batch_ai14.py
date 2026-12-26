# staff: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad085', 'staff_left', 'B', 'metro', 'ജോലി വിട്ട സ്റ്റാഫ്\nഎതിരാളിയുടെ കൂടെ ചേരുന്നത്\nതടയാൻ പറ്റുമോ?', [('A', 'wide', 'കിരണേ, എന്റെ മെയിൻ സ്റ്റാഫ് തൊട്ടടുത്ത കടയിൽ ജോലിക്ക് കയറി.'), ('V', 'V', 'അഞ്ജലീ, ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 27 പ്രകാരം ഇത് തടയാൻ പ്രയാസമാണ്.'), ('A', 'A', 'കമ്പനി രഹസ്യങ്ങളും ഐപി അവകാശങ്ങളും കരാറിൽ സംരക്ഷിക്കുക.'), ('V', 'wide', 'ജോലിയിൽ ഇരിക്കുമ്പോൾ മറ്റ് സ്ഥാപനങ്ങളിൽ പോകുന്നത് തടയാം.')],
 'ഡാറ്റയും രഹസ്യങ്ങളും\nകരാറിൽ സംരക്ഷിക്കൂ', topics.CTAS['staff'][0], theme='new',
 cap_ml='ജീവനക്കാർ ജോലി വിട്ടു പോകുമ്പോൾ നിങ്ങളുടെ ബിസിനസ് രഹസ്യങ്ങൾ ചോരാതെ നോക്കണം. നോൺ-കോംപീറ്റ് കരാറുകൾക്ക് ഇന്ത്യയിൽ പരിമിതികളുണ്ട്. നിങ്ങളുടെ അനുഭവം താഴെ പറയൂ.',
 cap_en='Protect your business secrets when employees exit. Non-compete clauses have limitations in India, so focus on confidentiality. Tell us your experience below.',
 cap_mg='Staff joli vittu pokumbol business rahasyangal chorathe nokkanam. Non-compete kararkalkku India-yil parimithikalundu. Ningalude anubhavam thazhe parayu.')

toon('sax10', 'staff_left', 'B', {'A': 'സുമയ്യ', 'B': 'ഉമ്മൂമ്മ', 'C': 'ഷഹാന'}, 'എതിരാളിയുടെ കൂടെ\nപോയ സ്റ്റാഫിനെതിരെ\nകേസ് കൊടുക്കാമോ?', [('A', 'ഉമ്മൂമ്മേ, എതിരാളിയുടെ കൂടെ പോയ പഴയ സ്റ്റാഫിനെതിരെ നമുക്ക് കേസ് കൊടുക്കാമോ?'), ('B', 'സുമയ്യേ, ജോലി കഴിഞ്ഞ് പോയതിന് ശേഷം മത്സരിച്ച് ജോലി ചെയ്യരുതെന്ന വ്യവസ്ഥ പലപ്പോഴും നിലനിൽക്കില്ല.'), ('A', 'അപ്പോൾ പിന്നെ ബിസിനസ് എങ്ങനെ സംരക്ഷിക്കും?'), ('B', 'വിവരങ്ങൾ രഹസ്യമായി സൂക്ഷിക്കൽ, ജോലി സമയത്തെ നിയമങ്ങൾ, സ്ഥാപനത്തിന്റെ സ്വത്ത് എന്നിവയിലൂടെയാണ് സംരക്ഷണം.')],
 {'title': 'സ്റ്റാഫ് മാറുമ്പോൾ', 'rows': [('നിയമം', 'സെക്ഷൻ 27'), ('സംരക്ഷണം', 'രഹസ്യ സ്വഭാവം'), ('മത്സരം', 'തടയാനാകില്ല')], 'total': ('ശ്രദ്ധിക്കുക', 'നിയമ വിദഗ്ദ്ധനെ കാണുക')},
 ['തൊഴിലിന് ശേഷമുള്ള നോൺ-കോംപീറ്റ് വ്യവസ്ഥകൾ സാധാരണയായി നിലനിൽക്കില്ല.', 'കമ്പനിയുടെ രഹസ്യങ്ങളും ഐപിയും സംരക്ഷിക്കുകയാണ് വഴി.'],
 'പോയ സ്റ്റാഫിന്റെ വിഷയത്തിൽ\nനിയമപരമായി മാത്രം നീങ്ങുക.', topics.CTAS['staff'][0], mentor='B', series='സുമയ്യയുടെ ആദ്യ ടീം', ep=10, next='തൊഴിൽ നിയമങ്ങൾ മാറ്റിയപ്പോൾ എന്താണ് പുതിയ വ്യവസ്ഥ?', scene='shop', theme='faq',
 cap_ml='സുമയ്യയുടെ ആദ്യ ടീം, എപ്പിസോഡ് 10: എതിരാളിയുടെ കൂടെ പോയ സ്റ്റാഫിനെതിരെ കേസ് കൊടുക്കാൻ പറ്റുമോ എന്ന് നോക്കാം. ജോലിയ്ക്ക് ശേഷമുള്ള മത്സരം ഒഴിവാക്കൽ വ്യവസ്ഥകൾ സാധാരണയായി നിയമപരമായി നിലനിൽക്കില്ല. സുപ്രധാന വിവരങ്ങളും രഹസ്യങ്ങളും സൂക്ഷിക്കുകയാണ് പ്രധാനം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.\n\nമാറ്റങ്ങൾ അറിയാൻ തുടർന്നും ഒപ്പമുണ്ടാകൂ.',
 cap_en='Sumayayude Aadhya Team, episode 10: Can you sue an ex-employee joining a rival? Post-employment non-compete clauses are generally void. Protect your business through confidentiality and IP assignment instead.\n\nFollow for more business insights.',
 cap_mg='Sumayayude Aadhya Team, episode 10: Rivalinte koode pona staffine ethire case kodukamo? Post-employment clauses void aanu. Confidentiality vachu business rakshikkuka.\n\nPinneyum ariyaan follow cheyyuka.')

