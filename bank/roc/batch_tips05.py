# ROC tips 05 (3 Dec), written as duo3d scenes (theme="tip"). Facts only from topics.FACTS_ROC; late-fee amounts only the
# statutory Rs 100 per day per form. No prices of ours.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_ROC, CTA_FILING = topics.CTA_ROC, topics.CTA_FILING

# reminder setup: three phone alarms, each five days before the due date
duo("rct016", "new_company_roc", "A", "home", "ഫോണിൽ 3 അലാറം.\nROC ലേറ്റ് ഫീ\nഒഴിവാക്കാൻ", [
 ("A","wide","അരുണേ, ROC-ൽ, അതായത് കമ്പനി ഫോമുകൾ ഫയൽ ചെയ്യുന്ന സർക്കാർ ഓഫീസിൽ, തീയതി എല്ലാ വർഷവും മറക്കുന്നു. എന്ത് ചെയ്യും?"),
 ("V","V","സ്നേഹേ, ഫോണിൽ മൂന്ന് അലാറം. ഒന്ന്: സെപ്റ്റംബർ 1. AGM-ഉം ഓരോ ഡയറക്ടറുടെയും KYC-യും 30-നുള്ളിൽ തീർക്കാൻ."),
 ("A","A","ബാക്കി രണ്ട്?"),
 ("V","V","AGM നടന്ന അന്ന് തന്നെ വെക്കുക: 25-ാം ദിവസം AOC-4, 55-ാം ദിവസം MGT-7. അവസാന തീയതിക്ക് അഞ്ച് ദിവസം മുമ്പ്."),
 ("A","wide","ദിവസം 100 രൂപ ലേറ്റ് ഫീ കൊടുക്കുന്നതിനേക്കാൾ എളുപ്പം."),
 ("V","wide","അലാറം ഫ്രീ, ലേറ്റ് ഫീ അല്ല.")],
 "അലാറം ഫ്രീ,\nലേറ്റ് ഫീ അല്ല", CTA_FILING, theme="tip",
 cap_ml="ROC (കമ്പനികൾ ഫോം ഫയൽ ചെയ്യുന്ന രജിസ്ട്രാർ ഓഫീസ്) തീയതികൾക്ക് ഫോണിൽ 3 അലാറം: സെപ്റ്റംബർ 1 (AGM-ഉം ഓരോ ഡയറക്ടറുടെയും DIR-3 KYC-യും 30-നുള്ളിൽ), AGM കഴിഞ്ഞ് 25-ാം ദിവസം AOC-4, 55-ാം ദിവസം MGT-7. വൈകിയാൽ ഓരോ ഫോമിനും ദിവസം 100 രൂപ. ഇന്ന് തന്നെ സെറ്റ് ചെയ്തോ?",
 cap_en="Three phone alarms for your company's ROC (Registrar of Companies) dates: 1 September (AGM and every director's DIR-3 KYC by the 30th), day 25 after the AGM for AOC-4 (due in 30 days) and day 55 for MGT-7 (due in 60 days). Late filing costs Rs 100 per day per form. Set them today?",
 cap_mg="ROC theeyathikalkku phone-il 3 alarm: September 1 (AGM-um oro director-udeyum DIR-3 KYC-yum 30-nullil), AGM kazhinju 25-aam divasam AOC-4, 55-aam divasam MGT-7. Vaikiyaal oro form-inum divasam 100 roopa. Innu thanne set cheytho?")
