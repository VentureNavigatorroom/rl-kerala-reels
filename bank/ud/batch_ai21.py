# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd149', 'trader_ud', 'A', 'rooftop', 'മൈക്രോ സ്മാൾ\nപരിധി മാറിയത്\nഅറിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, ടേൺഓവർ കണക്കാക്കുമ്പോൾ പുതിയ പരിധി നോക്കേണ്ടേ?'), ('V', 'V', 'ആര്യേ, പഴയ കണക്കുകൾ തന്നെയാണോ ഇപ്പോഴും ബാധകമായിട്ടുള്ളത്?'), ('A', 'A', 'മൈക്രോ, സ്മാൾ യൂണിറ്റുകളുടെ നിക്ഷേപവും ടേൺഓവർ പരിധിയും മാറിയിട്ടുണ്ട്.'), ('V', 'wide', 'പുതിയ നിയമപ്രകാരം തുകകൾ കൃത്യമായി പരിശോധിക്കുക.')],
 'പുതിയ പരിധി\nശ്രദ്ധയോടെ അറിയുക.', topics.CTAS['ud'][0], theme='new',
 cap_ml='ബിസിനസ് തരംതിരിക്കുന്നതിനുള്ള പുതിയ നിക്ഷേപവും ടേൺഓവർ പരിധികളും എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='Check out the revised investment and turnover limits for micro, small, and medium businesses.',
 cap_mg='New turnover limits അറിയാമോ? വിശദവിവരങ്ങൾ വായിക്കൂ.')

