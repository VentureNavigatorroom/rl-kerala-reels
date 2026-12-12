# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd107', 'agency_client', 'B', 'office', 'സുഹൃത്ത് പുതിയ ബിസിനസ്സ് തുടങ്ങുന്നു', [('A', 'wide', 'രാഹുലേ, സുഹൃത്ത് പുതിയ കമ്പനിയുമായി കരാർ ഒപ്പിടുന്നു.'), ('V', 'V', 'നേഹ, രഹസ്യ കരാറിനെക്കുറിച്ച് അവന് അറിയാമോ?'), ('A', 'A', 'നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്ത കരാർ വേണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കോടതിയിൽ പ്രശ്നമാകും.')],
 'ബിസിനസ്സ് തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['nda'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഈ വിവരം പങ്കിടുക. കരാറുകൾ ഒപ്പിടും മുൻപ് നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം. ഈ റീൽ ആർക്കാണ് അയക്കേണ്ടത്?',
 cap_en='Share this with your friend who is starting a new business. Know the rules before signing contracts. Send this to someone starting a shop.',
 cap_mg='Puthiya business thudangunna ningalude koottukarkku ee vivaram share cheyyuka. Agreements oppidum munp niyamangal arinjirikkanam. Send this to your friend.')

