# GST batch 10 (3 Dec, 08:17 slot, session B): HANDOVER 5b fix-it: crossed the limit months ago, never registered.
# Facts only from topics.FACTS_GST. Notices and the 3-year return bar are NOT in FACTS_GST, so they are left out until verified.
# No fees of ours, no promises of approval. Invented names, sectors and towns.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CG, CL, CP = topics.CTA_GST, topics.CTA_LIMIT, topics.CTA_PENALTY

# Fix-it: services turnover crossed 20 lakh eight months ago -> register now; the longer you wait, the more interest
duo("gd064", "service_pro", "A", "photocopy", "20 ലക്ഷം കടന്നിട്ട്\nഎട്ട് മാസം.\nGST ഇപ്പോഴും ഇല്ല.", [
 ("A","wide","ഉണ്ണി, DTP, പ്രിന്റിംഗ് സർവീസ് വരുമാനം 20 ലക്ഷം കടന്നിട്ട് എട്ട് മാസമായി. ഇനി എടുത്താൽ പിടിക്കപ്പെടുമോ?"),
 ("V","V","അശ്വതി, പേടിച്ച് ഒളിക്കുന്നതാ വലിയ തെറ്റ്. സർവീസിന് കേരളത്തിൽ 20 ലക്ഷം കടന്നാൽ GST രജിസ്ട്രേഷൻ നിർബന്ധം."),
 ("A","A","വൈകിയതിന് എന്ത് വരും?"),
 ("V","wide","കൊടുക്കേണ്ട ടാക്സ്, 18% പലിശ, പിന്നെ 10,000 രൂപ അല്ലെങ്കിൽ ടാക്സിന്റെ 10%, ഏതാണോ കൂടുതൽ അത് പിഴ. ഓരോ മാസവും പലിശ കൂടും."),
 ("A","A","അപ്പോ ഇന്ന് അപേക്ഷിച്ചാൽ നാളത്തെ പലിശ ഒഴിവാകും."),
 ("V","wide","വൈകി, പക്ഷേ ഇനിയും വൈകരുത്.")],
 "വൈകി,\nഇനിയും വൈകരുത്", CP, theme="faq",
 cap_ml="GST ലിമിറ്റ് കടന്നിട്ട് മാസങ്ങളായോ? കേരളത്തിൽ സർവീസിന് 20 ലക്ഷം, ഗുഡ്സിന് 40 ലക്ഷം കടന്നാൽ രജിസ്ട്രേഷൻ നിർബന്ധം. വൈകിയാൽ ടാക്സ്, 18% പലിശ, 10,000 രൂപ അല്ലെങ്കിൽ ടാക്സിന്റെ 10% (ഏതാണോ കൂടുതൽ) പിഴ. ഒളിക്കാതെ ഇന്ന് അപേക്ഷിക്കൂ. നിങ്ങൾ ലിമിറ്റ് കടന്നത് എപ്പോൾ?",
 cap_en="Crossed the GST limit months ago? In Kerala, registration is compulsory above Rs 20 lakh for services and Rs 40 lakh for goods. Late means the tax, 18% interest and a penalty of Rs 10,000 or 10% of the tax, whichever is higher. Apply today instead of hiding. When did you cross the limit?",
 cap_mg="GST limit kadannittu maasangalaayo? Keralathil service-inu 20 laksham, goods-inu 40 laksham kadannaal registration nirbandham. Vaikiyaal tax, 18% palisha, 10,000 roopa allenkil tax-inte 10% (ethaano kooduthal) pizha. Olikkaathe innu apekshikku. Ningal limit kadannathu eppol?")
