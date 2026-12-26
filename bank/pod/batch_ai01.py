# pod: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('syd001', 'student_founder', 'A', 'metro', 'നിങ്ങളുടെ കഥ ലോകത്തോട് പറയൂ', [('A', 'wide', 'കിരണേ, നിങ്ങളും ഒരു സംരംഭം തുടങ്ങാൻ ശ്രമിക്കുന്നുണ്ടോ'), ('V', 'V', 'അഞ്ജലീ, നിങ്ങളുടെ ബിസിനസ്സ് കഥ ഞങ്ങളുമായി പങ്കിടാമോ'), ('A', 'A', 'കഷ്ടപ്പാടുകളും വിജയങ്ങളും മറ്റുള്ളവരിലേക്ക് എത്തട്ടെ'), ('V', 'wide', 'ഞങ്ങളുടെ പോഡ്കാസ്റ്റിൽ നിങ്ങളുടെ കഥ പറയാം')],
 'നിങ്ങളുടെ കഥ\nഇന്ന് അയക്കൂ', topics.CTAS['pod'][0], theme='new',
 cap_ml='നിങ്ങളുടെ സംരംഭക കഥ ഞങ്ങളുടെ പോഡ്കാസ്റ്റിൽ പങ്കിടാം. മിസ്റ്ററി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Share your founder story with us. Comment MYSTORY to feature.',
 cap_mg='Ningalude founder story podcast-il share cheyyoo. MYSTORY ennu comment cheyyoo.')

