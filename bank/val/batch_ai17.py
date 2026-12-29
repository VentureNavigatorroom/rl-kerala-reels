# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd087', 'raising_round', 'B', 'office', 'ലാഭം പൂജ്യമെങ്കിൽ\nമൂല്യവും പൂജ്യമോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിക്ക് നിലവിൽ ലാഭം ഇല്ലെങ്കിലും ബിസിനസ്സ് മുന്നോട്ട് കൊണ്ടുപോകാം.'), ('V', 'V', 'നേഹ, അങ്ങനെയാണെങ്കിൽ മൂല്യം എങ്ങനെ വരും?'), ('A', 'A', 'ഭാവിയിലെ വളർച്ചയും വിപണി സാധ്യതയും അടിസ്ഥാനമാക്കിയാണ് ഇത് കാണുന്നത്.'), ('V', 'wide', 'കൃത്യമായ രീതിയിലൂടെ കമ്പനിയുടെ യഥാർത്ഥ മൂല്യം കണ്ടെത്താം.')],
 'ലാഭമില്ലെങ്കിലും മൂല്യമുണ്ട്\nസാധ്യതകൾ തിരിച്ചറിയുക', topics.CTAS['val'][1], theme='new',
 cap_ml='ലാഭമില്ലാത്ത കമ്പനികളുടെ മൂല്യനിർണ്ണയം എങ്ങനെ ബാധകമാകുന്നു.',
 cap_en='How company valuation works even with zero profit.',
 cap_mg='Labham illenkilum company valuation engane varunnu.')

