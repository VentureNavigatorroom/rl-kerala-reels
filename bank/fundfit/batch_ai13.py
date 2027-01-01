# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('ffk005', 'stock_credit', 'A', 'കടമായി സ്റ്റോക്ക് എടുത്താൽ\nചെലവുണ്ടോ?', [('W', 'wide', 'സപ്ലയർ കടം തരുമ്പോൾ അനൂപ് ചോദിച്ചു: സത്യം പറ, ഇത് ഫ്രീ ആണെന്ന് കരുതി ഞാൻ വലിയ കുഴിയിൽ ചാടുകയാണോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ നോക്ക്, ആ കട വിലയും ക്യാഷ് ഡിസ്കൗണ്ടും നീ ശ്രദ്ധിക്കുന്നുണ്ടോ?'), ('W', 'close', 'സപ്ലയർ തരുന്ന കടത്തിന് എന്ത് ഒളിഞ്ഞിരിക്കുന്ന ചെലവാണ് ഉള്ളത്?'), ('K', 'panel:delivery', 'അനൂപ് ചെയ്തതുപോലെ സപ്ലയറുടെ കട വിലയും ക്യാഷ് ഡിസ്കൗണ്ടും വിലയിരുത്തുക.'), ('K', 'panel:bank', 'ചിലപ്പോൾ വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ ആണ് ഇതിനേക്കാൾ ലാഭകരം.'), ('W', 'wide', 'പെട്ടെന്ന് കാണാത്ത പല ചെലവുകളും ഇതിലുണ്ട്.'), ('K', 'panel:shield', 'കടം വാങ്ങും മുൻപ് പലിശയും ലാഭവും കണക്കാക്കുക.'), ('K', 'react:laugh', 'കൃത്യമായ പ്ലാനിങ് ഉണ്ടെങ്കിൽ നഷ്ടം ഒഴിവാക്കാം.'), ('W', 'wide', 'ഇനി കച്ചവടം കൂടുതൽ കൃത്യമായി നോക്കാം.')],
 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ\nഒളിഞ്ഞിരിക്കുന്ന ചെലവ് നോക്കൂ.', topics.CTAS['fundfit'][1], example='അനൂപ്', theme='faq', opener='shop',
 cap_ml='സപ്ലയറുടെ പക്കൽ നിന്ന് കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മറഞ്ഞിരിക്കുന്ന ചെലവുകൾ എന്തൊക്കെ?',
 cap_en='What are the hidden costs of taking stock on credit from suppliers? Check before you decide.',
 cap_mg='സ്റ്റോക്ക് കടമായി എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.')

