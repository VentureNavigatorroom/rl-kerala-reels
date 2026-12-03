# raise toon 02 (3 Dec, 08:17 run): "അനഘയുടെ ആദ്യ റൗണ്ട്" eps 5-6 (CURRICULUM raise angles 5, 6 + 14). Facts only from topics.FACTS_RAISE / FACTS_INC.
# Never promise funding, a grant, selection, an investor, a valuation or a timeline; never say a scheme is open; no amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PRESEED, CTA_RAISE = topics.CTA_PRESEED, topics.CTA_RAISE
SER = "അനഘയുടെ ആദ്യ റൗണ്ട്"
CAST = {"A": ("അനഘ", "young_woman"), "B": ("അമ്മൂമ്മ", "ammachi"), "C": ("ഗോകുൽ", "young_man")}

toon("rzx05", "preseed_mvp", "B", CAST, "\"ഇൻകുബേറ്ററിൽ\nകയറി, ഇനി\nഫണ്ട് റെഡി!\"", [
 ("C", "അനഘേ, ഇൻകുബേറ്ററിൽ സെലക്ഷൻ കിട്ടി! ഇനി ഫണ്ട് അവർ തരുമല്ലോ, ഇൻവെസ്റ്ററെ തേടേണ്ട."),
 ("A", "അമ്മൂമ്മേ, ഇൻകുബേഷൻ എന്നാൽ പണം കിട്ടും എന്നാണോ?"),
 ("B", "അല്ല മോളേ. ഇൻകുബേറ്റർ മിക്കപ്പോഴും ഇടം, മെന്റർമാർ, ബന്ധങ്ങൾ തരും. പണം ഉറപ്പല്ല."),
 ("A", "ഗ്രാന്റ് കിട്ടിയാലോ?"),
 ("B", "ഗ്രാന്റ് പല ഘട്ടങ്ങളായി വരും, ഓരോന്നിനും ചെലവാക്കിയതിന്റെ കണക്ക് വേണം. ഓരോ സ്കീമിന്റെയും നിയമം ഔദ്യോഗിക പേജിൽ വായിക്കണം.")],
 dict(title="ഇൻവെസ്റ്ററിന് മുമ്പ്", rows=[("ഇൻകുബേറ്റർ", "ഇടം, മെന്റർ, ബന്ധങ്ങൾ"), ("ഗ്രാന്റ്", "ഘട്ടങ്ങളായി, കണക്കോടെ"), ("ചില ഫണ്ടുകൾ", "ലോൺ അല്ലെങ്കിൽ ഷെയർ")], total=("ഇൻകുബേറ്റഡ്", "ഫണ്ടഡ് അല്ല")),
 ["ഇൻകുബേഷൻ ഒരു തുടക്കമാണ്, ഫണ്ട് അല്ല.", "ഫണ്ട് എന്ന് കേട്ടാൽ ചോദിക്കുക: ഗ്രാന്റോ ലോണോ ഷെയറോ?"],
 "ഇൻകുബേറ്റഡ് എന്നാൽ\nഫണ്ടഡ് അല്ല", CTA_RAISE, mentor="B", series=SER, ep=5, next="പ്രീ-സീഡ്: എത്ര ചോദിക്കണം?", scene="home", theme="faq",
 cap_ml="ഇൻകുബേറ്ററിൽ കയറിയാൽ ഫണ്ട് ഉറപ്പ് എന്ന് കരുതിയോ? ഇൻകുബേറ്റർ മിക്കപ്പോഴും ഇടം, മെന്റർമാർ, ബന്ധങ്ങൾ തരും; ഗ്രാന്റ് ഘട്ടങ്ങളായി, ചെലവാക്കിയ കണക്കോടെ; ചില \"ഫണ്ടുകൾ\" ലോണോ ഷെയറോ ആണ്. ഓരോ സ്കീമും ഔദ്യോഗിക പേജിൽ നോക്കൂ. നിങ്ങൾക്ക് കിട്ടിയത് ഏതാ?",
 cap_en="Think getting into an incubator means funding? Incubators mostly give space, mentors and contacts; grants come in stages with spending accounts; some 'funds' are loans or equity. Check each scheme on its official page. Which one did you get?",
 cap_mg="Incubator-il kayariyaal fund urappu ennu karuthiyo? Incubator mikkappozhum space, mentors, contacts tharum; grant ghattangalaayi, chelavaakkiya kanakkode; chila 'funds' loan-o share-o aanu. Oro scheme-um official page-il nokku. Ningalkku kittiyathu ethaa?")

toon("rzx06", "preseed_mvp", "A", CAST, "\"എത്ര വേണം?\"\n\"കിട്ടുന്നത്ര!\"\nഇൻവെസ്റ്റർ എഴുന്നേറ്റു", [
 ("C", "അനഘേ, പ്രീ-സീഡ് ഇൻവെസ്റ്റർ എത്ര വേണം എന്ന് ചോദിച്ചപ്പോ, കിട്ടുന്നത്ര എന്ന് പറഞ്ഞു. മീറ്റിംഗ് അവിടെ തീർന്നു."),
 ("A", "അമ്മൂമ്മേ, പ്രീ-സീഡ് എന്നാൽ എന്താ? എത്ര ചോദിക്കണം?"),
 ("B", "ഐഡിയയിൽ നിന്നോ മാതൃകയിൽ നിന്നോ ആദ്യത്തെ ചെറിയ ഉൽപ്പന്നം, അതായത് എംവിപി വരെ എത്താനുള്ള പണം."),
 ("A", "അപ്പോ സംഖ്യ എങ്ങനെ കണ്ടുപിടിക്കും?"),
 ("B", "അടുത്ത നാഴികക്കല്ല് നോക്കി: എത്ര, എന്തിന്, എപ്പോഴേക്ക്, അത് അടുത്ത റൗണ്ടിന് എന്ത് തെളിയിക്കും.")],
 dict(title="എത്ര ചോദിക്കണം", rows=[("എത്ര", "അടുത്ത നാഴികക്കല്ലിന്"), ("എന്തിന്", "ഓരോ ചെലവും എഴുതി"), ("എപ്പോഴേക്ക്", "എത്ര മാസം")], total=("തെളിയിക്കുന്നത്", "അടുത്ത റൗണ്ടിന്റെ കാരണം")),
 ["സംഖ്യ ഊഹമല്ല, നാഴികക്കല്ലിന്റെ കണക്കാണ്.", "ഡെക്കിലും വാക്കിലും ഒരേ സംഖ്യ."],
 "കിട്ടുന്നത്ര അല്ല,\nവേണ്ടത്ര", CTA_PRESEED, mentor="B", series=SER, ep=6, next="ഡെക്കിൽ ഒന്ന്, വാക്കിൽ വേറൊന്ന്", scene="home", theme="faq",
 cap_ml="\"എത്ര വേണം?\" എന്ന ചോദ്യത്തിന് \"കിട്ടുന്നത്ര\" എന്ന് പറഞ്ഞോ? പ്രീ-സീഡ് പണം ഐഡിയയിൽ നിന്ന് എംവിപി (ആദ്യത്തെ ചെറിയ ഉൽപ്പന്നം) വരെ എത്താനാണ്. സംഖ്യ അടുത്ത നാഴികക്കല്ല് നോക്കി: എത്ര, എന്തിന്, എപ്പോഴേക്ക്, എന്ത് തെളിയിക്കും. നിങ്ങളുടെ അടുത്ത നാഴികക്കല്ല് എന്താ?",
 cap_en="Answered 'as much as I can get' when an investor asked how much? Pre-seed money takes you from idea or prototype to an MVP (the first small product). Work the figure from the next milestone: how much, for what, by when and what it proves for the next round. What is your next milestone?",
 cap_mg="'Ethra venam?' enna chodyathinu 'kittunnathra' ennu paranjo? Pre-seed paisa idea-yil ninnu MVP (aadyathe cheriya product) vare ethaanaanu. Sankhya adutha milestone nokki: ethra, enthinu, eppozhekku, enthu theliyikkum. Ningalude adutha milestone enthaa?")
