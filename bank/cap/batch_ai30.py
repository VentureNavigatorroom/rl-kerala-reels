# cap: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd258', 'share_transfer', 'A', 'beach', 'ഷെയർ കൈമാറ്റം\nകഴിഞ്ഞാൽ ROC\nഅറിയേണ്ടതുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, ഞാൻ എന്റെ പകുതി ഷെയറുകൾ പുതിയ പാർട്ണർക്ക് കൈമാറി.'), ('V', 'V', 'ദിവ്യേ, ഇത് കമ്പനിയുടെ രജിസ്റ്ററിൽ എഴുതുകയും ROC അറിയിക്കുകയും ചെയ്തോ?'), ('A', 'A', 'അതിപ്പോൾ അറിയിക്കണോ, നമ്മൾ തമ്മിൽ എഴുതി ഒപ്പിട്ടാൽ പോരേ?'), ('V', 'wide', 'ഷെയർ ട്രാൻസ്ഫർ രജിസ്റ്ററിൽ വരണം, ROC ഫയലിംഗിലും അത് കൃത്യമായി കാണിക്കണം.')],
 'കൈമാറ്റം ഔദ്യോഗികമായി\nരേഖപ്പെടുത്തണം', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഷെയർ കൈമാറ്റം നടത്തിയാൽ അത് കമ്പനിയുടെ രജിസ്റ്ററിലും ROC ഫയലിംഗിലും കൃത്യമായി വരണം. ഇത് നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='When shares are transferred, it must be recorded in the register and filed with the ROC. Send this to a friend who is running a business.',
 cap_mg='Share transfer nadathiyal athu companyude register-ilum ROC filing-ilum krithyamayi varanam. Ithu ningalude business cheyunna suhrithinu ayachu kodukku.')
