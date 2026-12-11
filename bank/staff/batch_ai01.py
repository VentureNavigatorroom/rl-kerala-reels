# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad029', 'staff_left', 'B', 'metro', 'പഴയ സ്റ്റാഫ് എതിരാളിയുടെ കൂടെ പോയാൽ?', [('A', 'wide', 'കിരണേ, നമ്മുടെ പഴയ സ്റ്റാഫ് എതിരാളി സ്ഥാപനത്തിൽ ചേർന്നു.'), ('V', 'V', 'അഞ്ജലീ, ക്ലയന്റ് വിവരങ്ങളും അവരെടുത്തോണ്ട് പോയോ?'), ('A', 'A', 'പോസ്റ്റ് എംപ്ലോയ്മെന്റ് നോൺ കോംപീറ്റ് പൊതുവെ നിലനിൽക്കില്ല.'), ('V', 'wide', 'തൊഴിലിൽ ഇരിക്കുമ്പോൾ തന്നെ വിവരങ്ങൾ സംരക്ഷിക്കണം.')],
 'കരാർ വ്യവസ്ഥകൾ\nതൊഴിൽ സമയത്ത് ബാധകം', topics.CTAS['staff'][1], theme='crm',
 cap_ml='ജോലി വിട്ട ശേഷം എതിരാളിയുടെ കൂടെ പോകുന്നവരെ തടയാൻ നോൺ കോംപീറ്റ് കരാറുകൾ പലപ്പോഴും കോടതി അനുവദിക്കാറില്ല.',
 cap_en='Post-employment non-compete clauses are generally not enforceable. Protect business data during employment.',
 cap_mg='Joli vitta sesham ethiraliyude koode pokunnavare thadayan non-compete kararangal palappozhum kodathi anuvadikarilla.')

desk('sak001', 'first_hire', 'A', 'സ്റ്റാഫിന് നിയമന ഉത്തരവ്\nനൽകേണ്ടതുണ്ടോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ സ്റ്റാഫിന് ലെറ്റർ കൊടുത്തില്ലെങ്കിൽ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ലേബർ കോഡുകൾ പ്രകാരം നീ തന്നെ ലെറ്റർ നൽകണം.'), ('W', 'close', 'കാര്യങ്ങൾ ഒക്കെ വെറുതെ വാക്കാൽ പറഞ്ഞാൽ പോരെ കൂട്ടുകാരാ?'), ('K', 'panel:docs', 'ജിതിൻ ജോലിയിൽ പ്രവേശിച്ച ദിവസം തന്നെ നിയമന ഉത്തരവ് നൽകി.'), ('K', 'panel:tick', 'റോൾ, ശമ്പളം, ജോലി സമയം എന്നിവ കൃത്യമായി എഴുതി വെക്കണം.'), ('W', 'think:laptop', 'അതൊക്കെ എവിടെയെങ്കിലും നോട്ട് ചെയ്തു വെച്ചാൽ പോരേ?'), ('K', 'panel:certificate', 'നിയമന ഉത്തരവ് നൽകുന്നത് ലേബർ കോഡുകൾ പ്രകാരം ബാധ്യതയാണ്.'), ('K', 'panel:shield', 'കൂടുതൽ അലവൻസുകൾ നൽകിയാൽ കണക്കുകളിൽ മാറ്റം വരും.'), ('W', 'gag:papers', 'നിയമങ്ങളും കണക്കുകളും ഓർക്കുമ്പോൾ തല പെരുത്തു പോകുന്നു!'), ('K', 'react:laugh', 'പേടിക്കേണ്ട, നിയമങ്ങൾ പാലിച്ച് മുന്നോട്ട് പോകാം.'), ('W', 'close', 'ശരി, ഇനി മുതൽ നിയമങ്ങൾ കൃത്യമായി പാലിക്കാം.')],
 'നിയമങ്ങൾ പാലിക്കൂ\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['staff'][0], example='ജിതിൻ', theme='new', opener='docs',
 cap_ml='ആദ്യ സ്റ്റാഫിനെ നിയമിക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകേണ്ടതിന്റെ പ്രാധാന്യം എന്താണ്? ലേബർ കോഡുകൾ അനുസരിച്ച് അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Why appointment letters are mandatory for your first hire under the latest Labour Codes. Essential terms to include.',
 cap_mg='ലഭ്യമായ ലേബർ കോഡുകൾ അനുസരിച്ച് ആദ്യ ജീവനക്കാരന് നിയമന ഉത്തരവ് നൽകേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ?')

