# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd083', 'advisor_equity', 'A', 'library', 'അഡ്വൈസർക്ക് നൽകുന്ന ഷെയറിന്\nവെസ്റ്റിംഗ് ഉണ്ടോ?', [('A', 'wide', 'അനൂപേ, സഹായം നൽകുന്ന അഡ്വൈസർക്ക്\nവെസ്റ്റിംഗ് ഇല്ലാതെ ഷെയർ കൊടുക്കരുത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഒപ്പമുള്ള കാലയളവിൽ മാത്രം\nഓഹരികൾ ഘട്ടം ഘട്ടമായി നൽകുക.'), ('A', 'A', 'സേവനം നിർത്തിയാൽ ബാക്കി\nഷെയറുകൾ കമ്പനിക്ക് തിരികെ കിട്ടും.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കമ്പനിയുടെ മൂല്യം\nപൂർണ്ണമായും നഷ്ടപ്പെടാം.')],
 'സേവനത്തിനൊപ്പം മാത്രം ഓഹരി.\nകമ്പനിയുടെ സുരക്ഷ പ്രധാനം.', topics.CTAS['sweat'][1], theme='new',
 cap_ml='അഡ്വൈസർമാർക്ക് വെസ്റ്റിംഗ് ഇല്ലാതെ ഓഹരികൾ നൽകുന്നത് ബിസിനസ്സിന് വലിയ ബാധ്യതയാകും. ഇതുപോലുള്ള നിയമങ്ങൾ സുഹൃത്തുക്കളിലേക്ക് എത്തിക്കൂ.',
 cap_en='Never give advisor equity without vesting conditions. Share this crucial tip with fellow startup founders.',
 cap_mg='Advisor-kku vesting illathe shares kodukkunnathu risk aanu. ee reethigal mattullavarakku share cheyyuka.')
