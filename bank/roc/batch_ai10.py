# roc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd075', 'new_company_roc', 'A', 'office', 'കമ്പനി തുടങ്ങി. 30 ദിവസം മറക്കരുത്', [('A', 'wide', 'രാഹുലേ, കമ്പനി റെജിസ്റ്റർ ചെയ്തു. പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'നേഹ, ആദ്യം ഒന്നു ഓർക്കണം. 30 ദിവസത്തിൽ കഴിഞ്ഞാൽ പെട്ടെന്ന് പകർന്നു പോകും.'), ('A', 'A', 'ആദ്യ ഓഡിറ്ററെ നിയമിക്കേണ്ടിയിരിക്കുന്നു. 30 ദിവസത്തിനുള്ളിൽ. അല്ലെങ്കിൽ പിഴ വരും.'), ('V', 'wide', 'കമ്പനി തുടങ്ങുമ്പോൾ ആദ്യ കടമ: ഓഡിറ്റർ നിയമിക്കുക.')],
 'ആദ്യ 30 ദിവസം\nഒഴിവാക്കരുത്', topics.CTAS['roc'][0], theme='faq',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങിയ ഉടൻ 30 ദിവസത്തിനുള്ളിൽ ആദ്യ ഓഡിറ്റർ നിയമിക്കണം. ഇത് മറന്നാൽ ROC-ൽ നിന്ന് പിഴ കിട്ടും. നിങ്ങളുടെ കമ്പനിയിൽ ഓഡിറ്റർ നിയയിച്ചിട്ടുണ്ടോ?',
 cap_en='Within 30 days of starting a Pvt Ltd company, you must appoint the first auditor. Missing this leads to penalties from ROC. Have you appointed an auditor yet?',
 cap_mg='Pvt Ltd company start chethu 30 dinathil first auditor niyamikkunam. Ithu maranna ROC-il pizh kittum. Ninge company-il auditor niyaichittundo?')

duo('rcd076', 'llp_owner', 'B', 'library', 'LLP ആണ്. പിന്നെ ഫയലിംഗ്?', [('A', 'wide', 'അനൂപേ, എനിക്ക് LLP ആണ്. പ്രൈവറ്റ് ലിമിറ്റഡ് അല്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോ ROC-ലേക്ക് ഫയലിംഗ് വേണ്ടേ?'), ('A', 'A', 'വേണം. ഫോം 11 മെയ് 30, ഫോം 8 ഒക്ടോബർ 30.'), ('V', 'wide', 'LLP-ഉം കമ്പനി പോലെ ഫയലിംഗ് ചെയ്യണം.')],
 'LLP\nമറക്കരുത്', topics.CTAS['roc'][0], theme='new',
 cap_ml='LLP ഉടമകൾക്ക് ROC-ൽ ഫയലിംഗ് ചെയ്യേണ്ടതുണ്ട്. ഫോം 11 മെയ് 30 വരെ, ഫോം 8 ഒക്ടോബർ 30 വരെ. നിങ്ങളുടെ LLP ഫയലിംഗ് ഓക്ക് ആണോ?',
 cap_en='LLP owners must file with ROC. Form 11 by May 30, Form 8 by Oct 30. Is your LLP filing active?',
 cap_mg='LLP owners ROC-il filing cheyyanthundo. Form 11 May 30 vare, Form 8 Oct 30 vare. Ninge LLP filing active aano?')

duo('rct077', 'new_company_roc', 'B', 'gym', '3 കാര്യം: 30 ദിവസം', [('A', 'wide', 'ജസ്റ്റിനേ, കമ്പനി തുടങ്ങിയപ്പോൾ 30 ദിവസത്തിൽ ചെയ്യേണ്ട 3 കാര്യം.'), ('V', 'V', 'റിയാ, എന്തൊക്കെ? സിരിയസായി ചോദിക്കുന്നു.'), ('A', 'A', '1. INC-20A 180 ദിവസം. 2. ആദ്യ ഓഡിറ്റർ 30 ദിവസം. 3. AGM തീയതി തീരുമാനിക്കുക.'), ('V', 'wide', 'ഇവ മറന്നാൽ പിഴയും സമയവും നഷ്ടം.')],
 'ആദ്യ 30 ദിവസം\nപ്ലാൻ ചെയ്യുക', topics.CTAS['roc'][0], theme='tip',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങിയപ്പോൾ 30 ദിവസത്തിക്കുള്ളിൽ ചെയ്യേണ്ട 3 കാര്യം: INC-20A, ആദ്യ ഓഡിറ്റർ, AGM തീരുമാനം. ഇവ മറക്കരുത്. നിങ്ങളുടെ കമ്പനിയിൽ ഇവ ചെയ്തുണ്ടോ?',
 cap_en='3 things to do within 30 days of starting a Pvt Ltd company: INC-20A, first auditor, AGM decision. Do not miss these. Have you done these?',
 cap_mg='Pvt Ltd company start chethu 30 dinathil cheyyenda 3 kaaryam: INC-20A, first auditor, AGM decision. Ithu marakaru. Ninge company-il ivu cheythundo?')

