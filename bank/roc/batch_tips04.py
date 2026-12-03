# ROC tips 04 (3 Dec 12:17 refill): duo3d tip scenes. theme="tip". Facts only from topics.FACTS_ROC. No fees for our services.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ROC, CTA_FILING = topics.CTA_ROC, topics.CTA_FILING

duo("rct014", "new_company_roc", "B", "office", "കമ്പനി തുടങ്ങി.\nആദ്യ 6 മാസത്തിൽ\nമറക്കുന്ന 2 കാര്യം", [
 ("A","wide","വിനോദേ, കമ്പനി രജിസ്റ്റർ ആയി. ഇനി ഒക്ടോബർ വരെ ഒന്നും ചെയ്യാനില്ലല്ലോ?"),
 ("V","V","ലക്ഷ്മീ, രണ്ടെണ്ണം ഉണ്ട്. ഒന്ന്: 30 ദിവസത്തിനകം ആദ്യ ഓഡിറ്ററെ നിയമിക്കണം."),
 ("A","A","രണ്ടാമത്തേത്?"),
 ("V","wide","INC-20A. ബിസിനസ് തുടങ്ങി എന്ന പ്രഖ്യാപനം. രജിസ്ട്രേഷൻ കഴിഞ്ഞ് 180 ദിവസത്തിനകം ഫയൽ ചെയ്യണം."),
 ("V","V","30 ദിവസം, 180 ദിവസം. രണ്ടും ഇന്ന് കലണ്ടറിൽ.")],
 "ഓഡിറ്റർ 30 ദിവസം,\nINC-20A 180 ദിവസം", CTA_ROC, theme="tip",
 cap_ml="പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് ആദ്യ മാസങ്ങളിൽ രണ്ട് തീയതി: 30 ദിവസത്തിനകം ആദ്യ ഓഡിറ്റർ, 180 ദിവസത്തിനകം INC-20A (ബിസിനസ് തുടങ്ങി എന്ന പ്രഖ്യാപനം). രണ്ടും രജിസ്ട്രേഷൻ തീയതി മുതൽ എണ്ണുക. നിങ്ങളുടെ INC-20A ഫയൽ ചെയ്തോ?",
 cap_en="Two early dates for a new private limited company: appoint the first auditor within 30 days, and file INC-20A (the declaration that business has commenced) within 180 days of incorporation. Count both from the incorporation date. Filed your INC-20A?",
 cap_mg="Puthiya private limited company-kku aadya maasangalil randu theeyathi: 30 divasathinakam aadya auditor, 180 divasathinakam INC-20A (business thudangi enna prakhyaapanam). Randum registration theeyathi muthal ennuka. Ningalude INC-20A file cheytho?")

duo("rct015", "late_filer", "B", "library", "സെപ്റ്റംബർ 30\nകഴിഞ്ഞാൽ\nഎണ്ണം തുടങ്ങും", [
 ("A","wide","ഷിബൂ, AGM സെപ്റ്റംബർ 30-ന് കഴിഞ്ഞു. ഇനി ഫോമുകൾ എപ്പോഴാ?"),
 ("V","V","ആതിരേ, AGM എന്നാൽ ഷെയർഹോൾഡർമാരുടെ വാർഷിക യോഗം. അതിൽ നിന്നാണ് എണ്ണം."),
 ("V","wide","AOC-4, അതായത് കണക്കുകൾ, 30 ദിവസത്തിനകം. MGT-7, വാർഷിക റിട്ടേൺ, 60 ദിവസത്തിനകം."),
 ("A","A","വൈകിയാൽ?"),
 ("V","V","ഓരോ ഫോമിനും ദിവസം 100 രൂപ, പരിധിയില്ല. AGM ദിവസം തന്നെ രണ്ട് തീയതിയും കുറിക്ക്.")],
 "AGM + 30 = AOC-4\nAGM + 60 = MGT-7", CTA_FILING, theme="tip",
 cap_ml="AGM (ഷെയർഹോൾഡർമാരുടെ വാർഷിക യോഗം) സെപ്റ്റംബർ 30-നകം. അതിന് ശേഷം AOC-4 (കണക്കുകൾ) 30 ദിവസത്തിനകം, MGT-7/7A (വാർഷിക റിട്ടേൺ) 60 ദിവസത്തിനകം. വൈകിയാൽ ഓരോ ഫോമിനും ദിവസം 100 രൂപ, പരിധിയില്ല. നിങ്ങളുടെ AGM തീയതി എന്ന്?",
 cap_en="The AGM (annual shareholders' meeting) is due by 30 September. After it, AOC-4 (the accounts) is due within 30 days and MGT-7/7A (the annual return) within 60 days. Late filing adds Rs 100 a day per form, with no cap. When was your AGM?",
 cap_mg="AGM (shareholders-inte vaarshika yogam) September 30-nakam. Athinu shesham AOC-4 (kanakkukal) 30 divasathinakam, MGT-7/7A (vaarshika return) 60 divasathinakam. Vaikiyaal oro form-inum divasam 100 roopa, paridhiyilla. Ningalude AGM theeyathi ennu?")
