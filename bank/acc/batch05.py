# acc batch 05 (1 Dec, 08:17 slot): 3D duo reels, curriculum angle 9 (explainers: ITR, TDS). Facts only from topics.FACTS_ACC.
# No fixed due dates, no tax amounts or rates, no fees of ours. Invented names and places.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ITR, CTA_ACCOUNTS = topics.CTA_ITR, topics.CTA_ACCOUNTS

# explainer (glossary ITR): a tailor thinks ITR is only for salaried people
duo('acd017', 'freelancer_itr', 'A', 'tailor', 'ശമ്പളക്കാർക്ക്\nമാത്രമല്ലേ\nഐടിആർ?', [
 ('V', 'V', 'ഉഷേ, ഐടിആർ എന്ന് എല്ലാവരും പറയുന്നു. അത് ശമ്പളക്കാർക്ക് മാത്രമല്ലേ?'),
 ('A', 'A', 'മോഹനാ, ഐടിആർ എന്നാൽ ഇൻകം ടാക്സ് റിട്ടേൺ: ഒരു വർഷത്തെ വരുമാനം സർക്കാരിനെ അറിയിക്കുന്ന ഫോം.'),
 ('V', 'V', 'തയ്യൽ കടയിലെ വരുമാനവും?'),
 ('A', 'A', 'അതും വരുമാനം തന്നെ. വൈകിയാൽ ലേറ്റ് ഫീ ഉണ്ട്. ലോണിനും വിസയ്ക്കും പലപ്പോഴും ഐടിആർ ചോദിക്കും.'),
 ('V', 'wide', 'കട നടത്തുന്നവനും ഫയൽ ചെയ്യണം എന്ന് അറിഞ്ഞില്ല.'),
 ('A', 'wide', 'തീയതി ടീമിനോട് ചോദിക്ക്.')],
 'കടയുടെ വരുമാനവും\nവരുമാനമാണ്', CTA_ITR, theme='faq',
 cap_ml='ഐടിആർ (ഇൻകം ടാക്സ് റിട്ടേൺ) എന്നാൽ ഒരു വർഷത്തെ വരുമാനം സർക്കാരിനെ അറിയിക്കുന്ന ഫോം. ശമ്പളക്കാർക്ക് മാത്രമല്ല, കട, ഫ്രീലാൻസ്, ബിസിനസ് വരുമാനവും വരും. വൈകിയാൽ ലേറ്റ് ഫീ. നിങ്ങളുടെ ഈ വർഷത്തെ ഐടിആർ ആര് നോക്കുന്നു?',
 cap_en='An ITR (income tax return) is the form where you report a year of income to the government. It is not only for salaried people: shop, freelance and business income count too, and a late return has a late fee. Who handles your ITR this year?',
 cap_mg='ITR (Income Tax Return) ennaal oru varshathe varumaanam sarkkaarine ariyikkunna form. Shambalakkaarkku maathramalla, kada, freelance, business varumaanavum varum. Vaikiyaal late fee. Ningalude ee varshathe ITR aaru nokkunnu?')

# explainer (glossary TDS): a freelancer sees less money than her invoice
duo('acd018', 'freelancer_itr', 'B', 'photocopy', 'ഇൻവോയ്സ് ഒന്ന്.\nഅക്കൗണ്ടിൽ വന്നത്\nകുറവ്', [
 ('A', 'wide', 'ഉണ്ണീ, ക്ലയന്റ് അയച്ച പണം ഇൻവോയ്സിനേക്കാൾ കുറവ്. ടിഡിഎസ് എന്ന് പറഞ്ഞു. പറ്റിച്ചതാണോ?'),
 ('V', 'V', 'അശ്വതീ, ടിഡിഎസ് എന്നാൽ ടാക്സ് ഡിഡക്റ്റഡ് അറ്റ് സോഴ്സ്. പണം തരുന്നയാൾ ഒരു ഭാഗം ടാക്സായി പിടിച്ച് സർക്കാരിൽ അടയ്ക്കും.'),
 ('A', 'A', 'അപ്പോൾ ആ പണം പോയോ?'),
 ('V', 'V', 'ഇല്ല, അത് നിന്റെ പാൻ നമ്പറിൽ നീ അടച്ച ടാക്സായി കാണും. ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ കണക്കിൽ എടുക്കാം.'),
 ('A', 'wide', 'അപ്പോൾ ഐടിആർ ഫയൽ ചെയ്യുന്നത് കൂടുതൽ പ്രധാനം.'),
 ('V', 'wide', 'അതെ.')],
 'പിടിച്ചത്\nപോയതല്ല', CTA_ITR, theme='faq',
 cap_ml='ടിഡിഎസ് (ടാക്സ് ഡിഡക്റ്റഡ് അറ്റ് സോഴ്സ്) എന്നാൽ പണം തരുന്നയാൾ ഒരു ഭാഗം ടാക്സായി പിടിച്ച് നിങ്ങളുടെ പാൻ നമ്പറിൽ സർക്കാരിൽ അടയ്ക്കുന്നത്. അത് നഷ്ടമല്ല: ഐടിആർ ഫയൽ ചെയ്യുമ്പോൾ കണക്കിൽ എടുക്കാം. നിങ്ങളുടെ പേയ്മെന്റിൽ ടിഡിഎസ് പിടിക്കാറുണ്ടോ?',
 cap_en="TDS (tax deducted at source) means the payer keeps back part of your payment as tax and deposits it against your PAN. It isn't lost: it is counted when you file your ITR. Is TDS cut from your payments?",
 cap_mg='TDS (Tax Deducted at Source) ennaal panam tharunnayaal oru bhaagam tax aayi pidichu ningalude PAN number-il sarkkaaril adaykkunnathu. Athu nashtamalla: ITR file cheyyumpol kanakkil edukkaam. Ningalude payment-il TDS pidikkaarundo?')
