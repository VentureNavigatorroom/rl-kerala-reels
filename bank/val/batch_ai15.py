# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd078', 'partner_exit', 'A', 'rooftop', 'പങ്കാളി ഇറങ്ങിപ്പോകുമ്പോൾ കണക്ക്\nഎങ്ങനെ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസിൽ നിന്ന് പാർട്ണർ പിന്മാറുമ്പോൾ തർക്കങ്ങൾ വരാം.'), ('V', 'V', 'ആര്യേ, അതിന് എന്താണ് പരിഹാരം?'), ('A', 'A', 'കമ്പനിയുടെ മൂല്യം തിട്ടപ്പെടുത്തണം.'), ('V', 'wide', 'നിയമപ്രകാരം കണക്കുകൾ തീർക്കാം.')],
 'കണക്കുകൾ തീർക്കാം,\nസൗഹൃദം കാക്കാം.', topics.CTAS['val'][0], theme='new',
 cap_ml='ബിസിനസിൽ നിന്ന് പാർട്ണർ പിന്മാറുമ്പോൾ മൂല്യം എങ്ങനെ നിർണ്ണയിക്കണമെന്ന് അറിയാം. ഈ പോസ്റ്റ് സുഹൃത്തുക്കൾക്ക് അയക്കൂ.',
 cap_en='Know how to calculate valuation when a partner exits the business. Send this post to friends.',
 cap_mg='Business-il ninnu partner pinmaarumbol valyuude engane nirnayikkanam ennariyoo.')

