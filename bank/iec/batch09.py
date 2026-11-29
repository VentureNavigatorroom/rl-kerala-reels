# iec batch09.py (29 Nov): importing stock. Learnings from anonymised calls; no names, places or figures from them.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_IEC, CTA_EXPORT = topics.CTA_IEC, topics.CTA_EXPORT

duo('ied101', 'importer', 'B', 'office', 'ടൗണിലെ എല്ലാ\nകടയിലും ഒരേ\nസാധനം', [('A', 'wide', 'രാഹുലേ, ടൗണിലെ എല്ലാ കടയിലും ഒരേ സാധനം. ഞാൻ നേരിട്ട് വിദേശത്ത് നിന്ന് ഇറക്കുമതി ചെയ്യാൻ ആലോചിക്കുന്നു.'), ('V', 'V', 'നേഹ, വ്യത്യസ്ത സാധനം നല്ല ഐഡിയയാണ്. പക്ഷേ ആദ്യം IEC വേണം.'), ('A', 'A', 'വേറെ എന്തൊക്കെ?'), ('V', 'V', 'കസ്റ്റംസ് ഡ്യൂട്ടി, ചില ഉൽപ്പന്നങ്ങൾക്ക് ഗുണനിലവാര നിയമങ്ങൾ, ഷിപ്പിംഗ് ചെലവ്. എല്ലാം കൂട്ടി ലാഭം കണക്കാക്കുക.'), ('A', 'wide', 'ചെറിയ ഓർഡറിൽ തുടങ്ങി നോക്കുക.'), ('V', 'wide', 'ഇറക്കുമതിക്ക് മുമ്പ് IEC.')],
 'ഇറക്കുമതിക്ക്\nമുമ്പ് IEC', CTA_IEC, theme='new',
 cap_ml='വിദേശത്ത് നിന്ന് നേരിട്ട് സ്റ്റോക്ക് ഇറക്കുമതി ചെയ്യാൻ IEC വേണം. കസ്റ്റംസ് ഡ്യൂട്ടി, ഉൽപ്പന്ന നിയമങ്ങൾ, ഷിപ്പിംഗ് എല്ലാം കൂട്ടി ലാഭം കണക്കാക്കി ചെറിയ ഓർഡറിൽ തുടങ്ങൂ. നിങ്ങൾ ഇറക്കുമതി ആലോചിക്കുന്നുണ്ടോ?',
 cap_en='Every shop in town stocks the same items, so he wants to import directly. You need an IEC first; add customs duty, product rules and shipping before working out the margin, and start with a small order. Are you planning to import?',
 cap_mg='Videshathu ninnu nerittu stock irakkumathi cheyyaan IEC venam. Customs duty, product niyamangal, shipping ellaam kootti laabham kanakkaakki cheriya order-il thudangu. Ningal irakkumathi aalochikkunnundo?')

