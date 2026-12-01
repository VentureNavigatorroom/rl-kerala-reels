# pay batch 05 (1 Dec, 08:17 slot): 3D duo reel, curriculum angle 9 (fix-it). Facts only from topics.FACTS_PAY.
# Inspections and disputes go to a labour-law professional; never promise an incentive. Invented names and places.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ESIC, CTA_PAYROLL = topics.CTA_ESIC, topics.CTA_PAYROLL

# fix-it (angle 9): a bakery gets a labour office letter and plans to ignore it
duo('pyd015', 'ten_staff', 'B', 'bakery', 'ലേബർ ഓഫീസിൽ\nനിന്ന് കത്ത്.\nമേശവലിപ്പിൽ ഇട്ടു', [
 ('A', 'wide', 'സാബുവേ, ലേബർ ഓഫീസിൽ നിന്ന് ഒരു കത്ത് വന്നു. പേടിച്ച് മേശവലിപ്പിൽ ഇട്ടു.'),
 ('V', 'V', 'ജിഷേ, അത് ഏറ്റവും മോശം വഴി. കത്തിൽ എന്ത് ചോദിക്കുന്നു, മറുപടിക്ക് എത്ര സമയം എന്ന് ആദ്യം നോക്ക്.'),
 ('A', 'A', 'ഹാജർ, ശമ്പള രേഖകൾ ചോദിക്കുന്നു.'),
 ('V', 'V', 'രേഖകൾ ഒരുക്ക്: അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ശമ്പള സ്ലിപ്പ്, ഇഎസ്ഐസി അടച്ചത്. എന്നിട്ട് ലേബർ നിയമം അറിയുന്ന ഒരു പ്രൊഫഷണലിനെ കാണിക്ക്.'),
 ('A', 'wide', 'ഒളിപ്പിച്ചാൽ പ്രശ്നം വലുതാകും.'),
 ('V', 'wide', 'സമയത്ത് മറുപടി.')],
 'ഒളിപ്പിക്കല്ല,\nസമയത്ത് മറുപടി', CTA_PAYROLL, theme='faq',
 cap_ml='ലേബർ ഓഫീസിൽ നിന്ന് കത്ത് വന്നാൽ മാറ്റി വെക്കരുത്. എന്ത് ചോദിക്കുന്നു, എത്ര സമയം എന്ന് നോക്കൂ; അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ശമ്പള രേഖ, ഇഎസ്ഐസി (ജീവനക്കാരുടെ ആരോഗ്യ ഇൻഷുറൻസ്) അടച്ചത് ഒരുക്കൂ; ലേബർ നിയമം അറിയുന്ന പ്രൊഫഷണലിനെ കാണിക്കൂ. നിങ്ങളുടെ രേഖകൾ ഒരിടത്ത് ഉണ്ടോ?',
 cap_en="If a labour office letter arrives, don't put it away. Check what it asks and the reply time, gather appointment letters, pay records and ESIC (employees' health insurance) payments, and show it to a labour-law professional. Are your records in one place?",
 cap_mg='Labour office-il ninnu kathu vannaal maatti vekkaruthu. Enthu chodikkunnu, ethra samayam ennu nokku; appointment letter, shambala rekha, ESIC (jeevanakkaarude aarogya insurance) adachathu orukku; labour niyamam ariyunna professional-ine kaanikku. Ningalude rekhakal oridathu undo?')
