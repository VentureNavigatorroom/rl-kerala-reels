# val: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd201', 'partner_exit', 'B', 'rooftop', 'പാർട്ണർ ബിസിനസ്സ് വിടുമ്പോൾ\nമൂല്യം എങ്ങനെ കണക്കാക്കും?', [('A', 'wide', 'ശ്യാമേ, ഒരു സഹസ്ഥാപകൻ കമ്പനി വിട്ടുപോകുമ്പോൾ ഓഹരികളുടെ മൂല്യം നിർണ്ണയിക്കേണ്ടി വരുന്നു.'), ('V', 'V', 'ആര്യേ, ഇത് ഏത് തീയതിയിലെ കണക്ക് വെച്ചാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'പുറത്തുപോകുന്ന സമയത്തെ ആസ്തികളും വരുമാനവും അടിസ്ഥാനമാക്കിയാണ് ഇത് കണക്കാക്കുന്നത്.'), ('V', 'wide', 'തർക്കങ്ങൾ ഒഴിവാക്കാൻ കൃത്യമായ രീതിയിലുള്ള മൂല്യനിർണ്ണയം സഹായകരമാകും.')],
 'പങ്കാളി പിരിയുമ്പോൾ\nകണക്കുകൾ വ്യക്തമാക്കുക', topics.CTAS['val'][1], theme='faq',
 cap_ml='പങ്കാളികൾ തമ്മിൽ പിരിയുമ്പോൾ ഓഹരി മൂല്യം കൃത്യമായി തിട്ടപ്പെടുത്തുന്നത് എങ്ങനെയാണെന്ന് അറിയുക.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='How to handle company valuation when a co-founder or partner exits the business.\n\nWhat are your thoughts on this? Comment below and we will cover the best questions.',
 cap_mg='Partner business vidumbol value engane kanakkanam? Commentsil chothikku.')
