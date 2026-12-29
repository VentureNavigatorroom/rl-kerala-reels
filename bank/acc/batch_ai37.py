# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd180', 'notice_holder', 'B', 'rooftop', 'GSTR-1 തെറ്റിയാൽ\n3B-യും തെറ്റും!', [('A', 'wide', 'ശ്യാമേ, സെയിൽസ് കണക്കുകൾ നൽകിയതിൽ ചെറിയൊരു തെറ്റ് വന്നു.'), ('V', 'V', 'ആര്യേ, അത് വലിയ പ്രശ്നമാകുമോ?'), ('A', 'A', 'GSTR-1 ലെ വിവരങ്ങൾ ആണ് 3B യിൽ ലോക്ക് ആകുന്നത്.'), ('V', 'wide', 'ആദ്യം അത് ശരിയാക്കുക.')],
 'ആദ്യം GSTR-1\nശരിയാക്കുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='GSTR-1 ലെ തെറ്റുകൾ 3B യെ ബാധിക്കും. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Errors in GSTR-1 lock into 3B. Share this with your business friends.',
 cap_mg='GSTR-1 mistakes affect 3B. Send this to your business friends.')

duo('acd181', 'new_company_acc', 'A', 'classroom', 'പുതിയ നിയമം:\nടാക്സ് വർഷം\nതുടങ്ങുന്നത് എപ്പോൾ?', [('A', 'wide', 'ആദർശേ, പഴയ നിയമങ്ങൾ അല്ല ഇനി ബാധകമാകുന്നത്.'), ('V', 'V', 'നിമ്മീ, പിന്നെ ഏതാണ് പുതിയ രീതി?'), ('A', 'A', 'ഇൻകം ടാക്സ് ആക്ട് മാറിയിട്ടുണ്ട്.'), ('V', 'wide', 'പുതിയ സെക്ഷനുകൾ അറിയുക.')],
 'പുതിയ നിയമങ്ങൾ\nമനസ്സിലാക്കുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='New income tax act is now in force. Send this update to your friends.',
 cap_mg='New income tax act is here. Send this update to your friends.')

