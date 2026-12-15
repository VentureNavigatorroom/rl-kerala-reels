# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd143', 'family_money', 'A', 'hospital', 'ഇൻവെസ്റ്ററുടെ പണം ഉടൻ ചെലവാക്കാമോ?', [('A', 'wide', 'ജോസഫേ, അക്കൗണ്ടിൽ ഇൻവെസ്റ്റ്\u200cമെന്റ് പണം എത്തിയിട്ടുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ഇന്ന് തന്നെ ഈ പൈസ ബിസിനസിന് എടുക്കാമോ?'), ('A', 'A', 'ഇല്ല, PAS-3 ഫയൽ ചെയ്യുന്നത് വരെ തൊടാൻ പാടില്ല.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ പൂർത്തിയാക്കണം.')],
 'രേഖകൾ ശരിയാകുന്നതിന് മുൻപ്\nപണം ചെലവാക്കരുത്', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ബിസിനസ്സിലേക്ക് നിക്ഷേപം വന്ന ഉടൻ പണം ചെലവാക്കാമോ? ഈ കൂട്ടുകാരന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Can you spend investment money immediately after receiving it? Send this to a friend starting a business.',
 cap_mg='Investment panam vannal udane selavakkamo? Business thudangunna aa kuttukkaranu ithu ayachu kodukku.')

