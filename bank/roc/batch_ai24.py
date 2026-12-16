# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd151', 'llp_owner', 'A', 'home', 'എൽഎൽപി കമ്പനിക്ക് രണ്ട് പ്രധാന ഫയലിംഗ്', [('A', 'wide', 'അരുണേ, നമ്മുടെ സ്ഥാപനം എൽഎൽപി അല്ലേ, പിന്നെ എന്ത് ഫയലിംഗ്?'), ('V', 'V', 'സ്നേഹേ, മെയ് മുപ്പതിനും ഒക്ടോബർ മുപ്പതിനും ഫോമുകൾ നൽകണം.'), ('A', 'A', 'ബിസിനസ് നടന്നിട്ടില്ലെങ്കിലും ഈ തീയതികൾ ബാധകമാണ്.'), ('V', 'wide', 'കൃത്യസമയത്ത് നൽകിയില്ലെങ്കിൽ വലിയ തുക പിഴ വരും.')],
 'എൽഎൽപി കണക്കുകൾ\nകൃത്യസമയത്ത് നൽകുക', topics.CTAS['roc'][1], theme='faq',
 cap_ml='എൽഎൽപി സ്ഥാപനങ്ങളുടെ പ്രധാന തീയതികൾ ഏെല്ലാമെന്ന് അറിയാമോ? എൽഎൽപി ഉള്ള സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Important filing dates for LLP owners. Send this to a friend running an LLP.',
 cap_mg='LLP filing dates that every owner should know. Send this to your friend running an LLP.')
